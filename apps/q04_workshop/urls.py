from django.urls import path
from . import views

app_name = 'q04_workshop'

urlpatterns = [
    path('', views.workshop_list, name='list'),
    path('workshop/<int:pk>/', views.workshop_detail, name='detail'),
    path('workshop/<int:pk>/register/', views.register_workshop, name='register'),
    path('my/', views.my_history, name='my_history'),
]
