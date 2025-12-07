from django.contrib import admin
from .models import FarmerDetails, CustomerDetails

@admin.register(FarmerDetails)
class FarmerDetailsAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'farm_name', 'email', 'contact_number', 'farm_location', 'role_id')
    search_fields = ('full_name', 'farm_name', 'email')  
    list_filter = ('role_id',)
    list_per_page = 10
    
@admin.register(CustomerDetails)
class CustomerDetailsAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'contact_number', 'address', 'role_id')
    search_fields = ('full_name', 'email')
    list_filter = ('role_id',)
    list_per_page = 10

