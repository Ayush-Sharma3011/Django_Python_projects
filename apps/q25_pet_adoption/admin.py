from django.contrib import admin
from .models import Animal, AdoptionEnquiry

@admin.register(Animal)
class AnimalAdmin(admin.ModelAdmin):
    list_display = ('name', 'species', 'breed', 'age_years', 'gender', 'is_adopted')
    list_filter = ('species', 'is_adopted')

@admin.register(AdoptionEnquiry)
class AdoptionEnquiryAdmin(admin.ModelAdmin):
    list_display = ('applicant_name', 'animal', 'phone', 'status', 'submitted_at')
