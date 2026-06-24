from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class UserModel(models.Model):
    nameend = models.CharField(max_length=100)
    surnameend = models.CharField(max_length=100)
    ageend = models.IntegerField()
    user = models.ForeignKey(AbstractUser, on_delete=models.CASCADE)

    def __str__(self):
        return self.nameend
    
    class Meta:
        db_table = 'user'