from django.urls import path
from . import views

app_name = 'q31_student_activity'

urlpatterns = [
    path('', views.activity_list, name='list'),
    path('activity/<int:pk>/', views.activity_detail, name='detail'),
    path('register/', views.register_activity, name='register'),
    path('register/<int:pk>/', views.register_activity, name='register_activity'),
    path('my/', views.my_registrations, name='my_registrations'),
    path('coordinator/', views.coordinator_panel, name='coordinator'),
]
