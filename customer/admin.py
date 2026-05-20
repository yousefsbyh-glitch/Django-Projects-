from django.contrib import admin
from .models import Customer

class CustomerAdmin(admin.ModelAdmin):
    list_display = ('name', 'email')  # show name and email in admin list

admin.site.register(Customer, CustomerAdmin)
