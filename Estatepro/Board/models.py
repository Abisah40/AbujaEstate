from django.db import models

# Create your models here.

class BoardMember(models.Model):
    board_image = models.ImageField(upload_to='board_images',blank=True,null=True)
    title = models.CharField(default='')
    name = models.CharField()
    position = models.CharField()
    bio = models.TextField(default='')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name