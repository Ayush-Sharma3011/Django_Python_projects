from django.contrib import admin
from .models import ProduceCategory, Produce, BuyerEnquiry

@admin.register(ProduceCategory)
class ProduceCategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)

@admin.register(Produce)
class ProduceAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'farmer_name', 'price_per_unit', 'stock_quantity')

@admin.register(BuyerEnquiry)
class BuyerEnquiryAdmin(admin.ModelAdmin):
    list_display = ('buyer', 'produce', 'quantity', 'created_at')
