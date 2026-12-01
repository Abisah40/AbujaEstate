from django.db import models
from django.utils import timezone
from django.conf import settings

# Create your models here.
class create_events(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    event_image = models.ImageField(upload_to='event_image',blank=True,null=True)

    # this will depict the user who created the event instead of the user id  
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='events', null=True)

    start_view_at = models.DateTimeField(default=timezone.now)
    last_view_at = models.DateTimeField(blank=True,null=True)

    view_count = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.title
        # This track duration | time to view event
    @property
    def Track_time(self):
            if self.last_view_at:
                return self.start_view_at - self.last_view_at
            return None