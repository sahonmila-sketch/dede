from django.db import models
from django.contrib.auth.models import AbstractUser


class UserModel(models.Model):
    name = models.CharField(max_length=100)
    surname = models.CharField(max_length=100)
    age = models.IntegerField()
    user = models.ForeignKey(AbstractUser, on_delete=models.CASCADE)
    def __str__(self):
        return self.name
    
    class Meta:
        db_table = "user"

# Create your models here.
