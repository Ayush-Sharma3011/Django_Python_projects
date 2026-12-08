from django.urls import path
from . import views

app_name = 'q24_community_event'

urlpatterns = [
    path('', views.event_list, name='list'),
    path('event/<int:pk>/', views.event_detail, name='detail'),
    path('signup/', views.signup_event, name='signup'),
    path('signup/<int:pk>/', views.signup_event, name='signup_event'),
    path('my/', views.my_signups, name='my_signups'),
    path('roster/', views.coordinator_roster, name='roster'),
]
