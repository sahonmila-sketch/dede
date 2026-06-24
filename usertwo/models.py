from django.db import models
from django.contrib.auth.models import AbstractUser

class UserModel(models.Model):
    name2 = models.CharField(max_length=100)
    surname2 = models.CharField(max_length=100)
    age2 = models.IntegerField()
    user = models.ForeignKey(AbstractUser, on_delete=models.CASCADE)

    def __str__(self):
        return self.name2
    class Meta:
        db_table = "usertwo"

# Create your models here.
