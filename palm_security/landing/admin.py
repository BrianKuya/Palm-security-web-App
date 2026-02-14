from django.contrib import admin
from .models import *
# Register your models here.
admin.site.register(ContactMessage)

from django.contrib import admin
from .models import Service

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['name', 'price', 'is_active']
    list_filter = ['is_active']
    search_fields = ['name']

admin.site.register(ServiceRequest)
admin.site.register(Workers)
admin.site.register(ApprovedRequests)