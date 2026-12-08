from django.urls import path
from . import views

app_name = 'q16_fitness_log'

urlpatterns = [
    path('', views.workout_list, name='list'),
    path('workout/<int:pk>/', views.workout_detail, name='detail'),
    path('new/', views.log_workout, name='new'),
]
