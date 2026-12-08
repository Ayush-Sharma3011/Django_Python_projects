from django.urls import path
from . import views

app_name = 'q29_mentor_portal'

urlpatterns = [
    path('', views.mentor_list, name='list'),
    path('mentor/<int:pk>/', views.mentor_detail, name='detail'),
    path('book/', views.book_appointment, name='book'),
    path('book/<int:pk>/', views.book_appointment, name='book_mentor'),
    path('my/', views.my_appointments, name='my_appointments'),
]
