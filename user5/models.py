from django.db import models
from django.contrib.auth.models import AbstractUser

class UserModel(models.Model):
    name5 = models.CharField(max_length=100)
    surname5 = models.CharField(max_length=100)
    age5 = models.IntegerField()
    user = models.ForeignKey(AbstractUser, on_delete=models.CASCADE)

    def __str__(self):
        return self.name5
    class Meta:
        db_table = "user5"

# Create your models here.
