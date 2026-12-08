from django.contrib import admin
from .models import Speaker, SessionProposal

@admin.register(Speaker)
class SpeakerAdmin(admin.ModelAdmin):
    list_display = ('name', 'organization', 'topic_expertise', 'email')

@admin.register(SessionProposal)
class SessionProposalAdmin(admin.ModelAdmin):
    list_display = ('title', 'submitter', 'speaker', 'status', 'submitted_at')
