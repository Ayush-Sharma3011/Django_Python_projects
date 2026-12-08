from django.urls import path
from . import views

app_name = 'q10_service_directory'

urlpatterns = [
    path('', views.service_list, name='list'),
    path('provider/<int:pk>/', views.service_detail, name='detail'),
    path('book/', views.book_appointment, name='book'),
    path('book/<int:pk>/', views.book_appointment, name='book_provider'),
    path('my/', views.my_appointments, name='my_appointments'),
]
