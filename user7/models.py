from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class UserModel(models.Model):
    name7 = models.CharField(max_length=100)
    surname7 = models.CharField(max_length=100)
    age7 = models.IntegerField()
    user = models.ForeignKey(AbstractUser, on_delete=models.CASCADE)

    def __str__(self):
        return self.name7
    class Meta:
        db_table = "user"