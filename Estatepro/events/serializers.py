from .models import create_events
from rest_framework import serializers

class EventSerializer(serializers.ModelSerializer):
    created_by = serializers.CharField(
        source='created_by.first_name',
        read_only=True,
        allow_null=True,
    )


    # This track duration | time to view event
    duration = serializers.SerializerMethodField()
    def get_duration(self, obj) -> float | None:
        end=obj.Track_time
        if obj.start_view_at and obj.last_view_at:
            return (obj.last_view_at - obj.start_view_at).total_seconds()
        return None
        

    class Meta:
        model = create_events
        fields = '__all__'
        read_only_fields = ['created_at','created_by','view_count']

