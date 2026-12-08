from django.urls import path
from . import views

app_name = 'q03_hostel_room'

urlpatterns = [
    path('', views.room_type_list, name='list'),
    path('room/<int:pk>/', views.room_type_detail, name='detail'),
    path('request/new/', views.submit_request, name='submit_request'),
    path('request/new/<int:room_pk>/', views.submit_request, name='submit_room_request'),
    path('my/', views.my_requests, name='my_requests'),
    path('warden/', views.warden_dashboard, name='warden_dashboard'),
    path('request/<int:pk>/<str:new_status>/', views.update_status, name='update_status'),
]
