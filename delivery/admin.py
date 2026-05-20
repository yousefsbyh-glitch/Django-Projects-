from django.contrib import admin
from .models import Delivery


class DeliveryAdmin(admin.ModelAdmin):
    list_display = ('name', 'customer_number', 'phone')

    list_editable = ('phone',)

    readonly_fields = ('customer_number',)


admin.site.register(Delivery, DeliveryAdmin)
