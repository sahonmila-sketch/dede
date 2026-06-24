from django.contrib import admin
from .models import UserModel

class UserAdmin(admin.ModelAdmin):
    list_display = ('id', 'name3', 'surname3', 'age3')

admin.site.register(UserModel, UserAdmin)
# Register your models here.
