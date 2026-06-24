from django.contrib import admin

# Register your models here.
from .models import UserModel

class UserAdmin(admin.ModelAdmin):
    list_display = ('id', 'name8', 'surname8', 'age8')

admin.site.register(UserModel, UserAdmin)
