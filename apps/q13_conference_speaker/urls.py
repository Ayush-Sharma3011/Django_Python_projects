from django.urls import path
from . import views

app_name = 'q13_conference_speaker'

urlpatterns = [
    path('', views.speaker_list, name='list'),
    path('speaker/<int:pk>/', views.speaker_detail, name='detail'),
    path('propose/', views.submit_proposal, name='propose'),
    path('my/', views.my_proposals, name='my_proposals'),
    path('organiser/', views.organiser_desk, name='organiser'),
]
