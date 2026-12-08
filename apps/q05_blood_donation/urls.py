from django.urls import path
from . import views

app_name = 'q05_blood_donation'

urlpatterns = [
    path('', views.drive_list, name='list'),
    path('drive/<int:pk>/', views.drive_detail, name='detail'),
    path('register/', views.register_volunteer, name='register'),
    path('register/<int:pk>/', views.register_volunteer, name='register_drive'),
    path('my/', views.my_history, name='my_history'),
    path('organiser/', views.organiser_view, name='organiser'),
]
