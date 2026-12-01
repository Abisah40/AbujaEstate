from django.db import models

# Create your models here.


class TeamMember(models.Model):
    title = models.CharField()
    team_image = models.ImageField(upload_to='team_image',blank=True,null=True)
    name = models.CharField()
    position = models.CharField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title