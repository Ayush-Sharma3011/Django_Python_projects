from django.contrib import admin
from .models import Exhibition, VisitBooking

@admin.register(Exhibition)
class ExhibitionAdmin(admin.ModelAdmin):
    list_display = ('title', 'curator', 'start_date', 'end_date', 'ticket_price')

@admin.register(VisitBooking)
class VisitBookingAdmin(admin.ModelAdmin):
    list_display = ('confirmation_token', 'user', 'exhibition', 'visit_date', 'tickets_count', 'total_amount')
