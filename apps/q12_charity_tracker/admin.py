from django.contrib import admin
from .models import Campaign, Pledge

@admin.register(Campaign)
class CampaignAdmin(admin.ModelAdmin):
    list_display = ('title', 'goal_amount', 'raised_amount', 'end_date', 'coordinator')

@admin.register(Pledge)
class PledgeAdmin(admin.ModelAdmin):
    list_display = ('user', 'campaign', 'amount', 'pledge_date')
