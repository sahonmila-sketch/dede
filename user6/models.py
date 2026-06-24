from django.db import models
from django.contrib.auth.models import AbstractUser


class UserModel(models.Model):
    name6 = models.CharField(max_length=100)
    surname6 = models.CharField(max_length=100)
    age6 = models.IntegerField()
    user = models.ForeignKey(AbstractUser, on_delete=models.CASCADE)

    def __str__(self):
        return self.name6
    class Meta:
        db_table = "user6"
# Create your models here.
