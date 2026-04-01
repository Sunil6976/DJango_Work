from django.contrib import admin
from myapp.models import *
# Register your models here.

admin.site.register(Category)
admin.site.register(Products)
admin.site.register(AddtoCart)


admin.site.register(Order)
admin.site.register(OrderDetail)
admin.site.register(Address)

admin.site.register(LoginInfo)
admin.site.register(RegisterInfo)
