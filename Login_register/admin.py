from django.contrib import admin

from Login_register.models import User_info


class login_registerAdmin(admin.ModelAdmin):
    list_display=('id','email','password')



admin.site.register(User_info,login_registerAdmin)
# Register your models here.
