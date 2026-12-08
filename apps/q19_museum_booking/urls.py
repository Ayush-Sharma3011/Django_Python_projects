from django.urls import path
from . import views

app_name = 'q19_museum_booking'

urlpatterns = [
    path('', views.exhibition_list, name='list'),
    path('exhibition/<int:pk>/', views.exhibition_detail, name='detail'),
    path('book/', views.book_visit, name='book'),
    path('book/<int:pk>/', views.book_visit, name='book_exhibition'),
    path('my/', views.my_bookings, name='my_bookings'),
]
