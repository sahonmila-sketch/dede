from django.contrib import admin
from .models import UserModel

class UserAdmin(admin.ModelAdmin):
    list_display = ('id', 'name7', 'surname7', 'age7')



# Register your models here.
admin.site.register(UserModel, UserAdmin)