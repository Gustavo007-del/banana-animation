from django.contrib import admin
from .models import Market, MarketItem, FarmerProfile

@admin.register(Market)
class MarketAdmin(admin.ModelAdmin):
    list_display = ['name', 'location', 'market_date', 'start_time', 'end_time', 'created_by']
    list_filter = ['market_date', 'created_at']
    search_fields = ['name', 'location']
    date_hierarchy = 'market_date'
    readonly_fields = ['id', 'created_at']

@admin.register(MarketItem)
class MarketItemAdmin(admin.ModelAdmin):
    list_display = ['product_name', 'market', 'farmer', 'quantity_available', 'unit', 'price']
    list_filter = ['market', 'unit', 'created_at']
    search_fields = ['product_name', 'description']
    readonly_fields = ['id', 'created_at', 'updated_at']

@admin.register(FarmerProfile)
class FarmerProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'farm_name', 'phone', 'is_verified_farmer', 'created_at']
    list_filter = ['is_verified_farmer', 'created_at']
    search_fields = ['user__username', 'farm_name', 'phone']
    readonly_fields = ['created_at']
