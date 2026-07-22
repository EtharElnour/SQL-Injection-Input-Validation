from django.db import models

# Create your models here.
class Technician(models.Model):
    username = models.CharField(max_length=50)
    password = models.CharField(max_length=50)
    role = models.CharField(max_length=50)

    def __str__(self):
        return self.username



class Part(models.Model):
    name = models.CharField(max_length=100)
    price = models.PositiveIntegerField()

    class Meta:
        db_table = "parts"

    def __str__(self):
        return self.name
