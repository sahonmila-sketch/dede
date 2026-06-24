from django.db import models
from django.contrib.auth.models import AbstractUser

class UserModel(models.Model):
    name3 = models.CharField(max_length=100)
    surname3 = models.CharField(max_length=100)
    age3 = models.IntegerField()
    user = models.ForeignKey(AbstractUser, on_delete=models.CASCADE)

    def __str__(self):
        return self.name3
    class Meta:
        db_table = "user3"

# Create your models here.
