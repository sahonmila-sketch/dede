from django.db import models
from django.contrib.auth.models import AbstractUser


class UserModel(models.Model):
    name4 = models.CharField(max_length=100)
    surname4 = models.CharField(max_length=100)
    age4 = models.IntegerField()
    user = models.ForeignKey(AbstractUser, on_delete=models.CASCADE)

    def __str__(self):
        return self.name4
    class Meta:
        db_table = "user4"
# Create your models here.
