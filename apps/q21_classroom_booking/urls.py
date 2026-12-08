from django.urls import path
from . import views

app_name = 'q21_classroom_booking'

urlpatterns = [
    path('', views.classroom_list, name='list'),
    path('room/<int:pk>/', views.classroom_detail, name='detail'),
    path('book/', views.book_room, name='book'),
    path('book/<int:pk>/', views.book_room, name='book_room'),
    path('my/', views.my_bookings, name='my_bookings'),
]
