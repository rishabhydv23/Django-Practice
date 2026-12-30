from django.db import models


class Item(models.Model):
    name =models.CharField(max_length=100)
    category =models.CharField(max_length=100)
    location =models.CharField(max_length=255)
    description =models.TextField()
    date = models.DateField()

    def __str__(self):
        return self.name

    
