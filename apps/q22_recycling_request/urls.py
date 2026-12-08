from django.urls import path
from . import views

app_name = 'q22_recycling_request'

urlpatterns = [
    path('', views.schedule_list, name='list'),
    path('schedule/<int:pk>/', views.schedule_detail, name='detail'),
    path('request/', views.request_pickup, name='request'),
    path('request/<int:pk>/', views.request_pickup, name='request_schedule'),
    path('my/', views.my_requests, name='my_requests'),
]
