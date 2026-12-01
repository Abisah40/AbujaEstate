from django.db import models

# Create your models here.
class create_property(models.Model):
    title = models.CharField()
    address = models.CharField()
    bedroom = models.IntegerField()
    bathroom = models.IntegerField()
    status = models.CharField(
        choices=[
            ('nil',''),
            ('Completed','completed | sold out'),
            ('Completed1','completed | For sold'),
            ('Completed2','completed | For rent'),
            ('Ongoing','ongoing | sold out'),
            ('Ongoing1','ongoing | For sale'),
            ('Ongoing2','ongoing | For rent'),
            ],default='')

    area = models.CharField(
        choices=[
            ('SQFT',''),
            ('250SQFT','250 sq ft'),
            ('300SQFT','300 sq ft'),
            ('350SQFT','350 sq ft'),
            ],default='')

    price = models.DecimalField(max_digits=12,decimal_places=2)

    description = models.TextField(max_length=500)
    image_property = models.ImageField(upload_to='image_property')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
