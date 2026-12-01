import copy

from django.db import migrations, models


def _copy_user_relations(connection, source_table, target_table, related_column):
    tables = set(connection.introspection.table_names())
    if source_table not in tables or target_table not in tables:
        return

    quote = connection.ops.quote_name
    source = quote(source_table)
    target = quote(target_table)
    user_column = quote('user_id')
    related = quote(related_column)
    with connection.cursor() as cursor:
        cursor.execute(
            f'''
            INSERT INTO {target} ({user_column}, {related})
            SELECT source.{user_column}, source.{related}
            FROM {source} AS source
            WHERE NOT EXISTS (
                SELECT 1 FROM {target} AS existing
                WHERE existing.{user_column} = source.{user_column}
                  AND existing.{related} = source.{related}
            )
            '''
        )


def _retarget_user_foreign_key(apps, schema_editor, app_label, model_name, field_name, old_user, new_user):
    model = apps.get_model(app_label, model_name)
    field = model._meta.get_field(field_name)
    table = model._meta.db_table
    with schema_editor.connection.cursor() as cursor:
        constraints = schema_editor.connection.introspection.get_constraints(cursor, table)
    current_table = next(
        (
            constraint['foreign_key'][0]
            for constraint in constraints.values()
            if field.column in constraint.get('columns', [])
            and constraint.get('foreign_key')
        ),
        None,
    )

    if current_table == new_user._meta.db_table:
        return
    if current_table != old_user._meta.db_table:
        raise RuntimeError(
            f'Unexpected foreign-key target for {app_label}.{model_name}.{field_name}: '
            f'{current_table!r}'
        )

    old_field = copy.deepcopy(field)
    old_field.remote_field.model = old_user
    new_field = copy.deepcopy(field)
    new_field.remote_field.model = new_user
    schema_editor.alter_field(model, old_field, new_field, strict=False)


def migrate_legacy_auth_users(apps, schema_editor):
    connection = schema_editor.connection
    alias = connection.alias
    tables = set(connection.introspection.table_names())
    if 'auth_user' not in tables:
        return

    User = apps.get_model('AccountAuth', 'User')
    quote = connection.ops.quote_name
    source_table = quote('auth_user')
    target_table = quote(User._meta.db_table)
    with connection.cursor() as cursor:
        cursor.execute(
            f'''
            SELECT id, password, last_login, username, first_name, last_name,
                   is_superuser, is_active, is_staff, date_joined, email
            FROM {source_table}
            '''
        )
        legacy_users = cursor.fetchall()
        cursor.execute(f'SELECT id, email FROM {target_table}')
        existing_users = cursor.fetchall()

    legacy_ids = {row[0] for row in legacy_users}
    existing_ids = {row[0] for row in existing_users}
    if legacy_ids & existing_ids:
        raise RuntimeError(
            'Cannot safely migrate built-in users: an ID already exists in AccountAuth.User.'
        )

    emails = [row[10] for row in legacy_users if row[10]]
    existing_emails = {row[1] for row in existing_users if row[1]}
    if len(emails) != len(set(emails)) or existing_emails.intersection(emails):
        raise RuntimeError(
            'Cannot safely migrate built-in users: duplicate email addresses conflict '
            'with AccountAuth.User.email uniqueness.'
        )

    columns = (
        'id',
        'password',
        'last_login',
        'first_name',
        'last_name',
        'staff_id',
        'date_joined',
        'is_superuser',
        'is_active',
        'is_staff',
        'legacy_username',
        'phone_number',
        'email',
        'otp',
        'otp_expires_at',
        'otp_verified',
    )
    quoted_columns = ', '.join(quote(column) for column in columns)
    placeholders = ', '.join(['%s'] * len(columns))
    insert = f'INSERT INTO {target_table} ({quoted_columns}) VALUES ({placeholders})'
    values = [
        (
            row[0],
            row[1],
            row[2],
            row[4],
            row[5],
            '',
            row[9],
            row[6],
            row[7],
            row[8],
            row[3] or '',
            None,
            row[10] or None,
            None,
            None,
            False,
        )
        for row in legacy_users
    ]
    with connection.cursor() as cursor:
        cursor.executemany(insert, values)

    through_tables = {
        'auth_user_groups': (
            User._meta.get_field('groups').remote_field.through._meta.db_table,
            'group_id',
        ),
        'auth_user_user_permissions': (
            User._meta.get_field('user_permissions').remote_field.through._meta.db_table,
            'permission_id',
        ),
    }
    for source, (target, related_column) in through_tables.items():
        _copy_user_relations(connection, source, target, related_column)

    BuiltinUser = apps.get_model('auth', 'User')
    for app_label, model_name, field_name in (
        ('events', 'create_events', 'created_by'),
        ('admin', 'LogEntry', 'user'),
    ):
        _retarget_user_foreign_key(
            apps,
            schema_editor,
            app_label,
            model_name,
            field_name,
            BuiltinUser,
            User,
        )


def restore_legacy_auth_foreign_keys(apps, schema_editor):
    BuiltinUser = apps.get_model('auth', 'User')
    User = apps.get_model('AccountAuth', 'User')
    for app_label, model_name, field_name in (
        ('events', 'create_events', 'created_by'),
        ('admin', 'LogEntry', 'user'),
    ):
        _retarget_user_foreign_key(
            apps,
            schema_editor,
            app_label,
            model_name,
            field_name,
            User,
            BuiltinUser,
        )


class Migration(migrations.Migration):

    dependencies = [
        ('AccountAuth', '0001_initial'),
        ('admin', '0003_logentry_add_action_flag_choices'),
        ('events', '0008_alter_create_events_last_view_at'),
    ]

    operations = [
        migrations.AddField(
            model_name='user',
            name='legacy_username',
            field=models.CharField(blank=True, default='', max_length=150),
        ),
        migrations.RunPython(
            migrate_legacy_auth_users,
            restore_legacy_auth_foreign_keys,
        ),
    ]
