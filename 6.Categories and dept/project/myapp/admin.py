from django.contrib import admin
from myapp.models import *
# Register your models here.
class ProductAdmin(admin.ModelAdmin):
    list_display=('name','price','qty')
    search_fields=('name','price','qty')




admin.site.register(Product,ProductAdmin)
