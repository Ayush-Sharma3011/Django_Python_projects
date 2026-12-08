from django.urls import path
from . import views

app_name = 'p02_student_registration'

urlpatterns = [
    path('', views.register_view, name='register'),
    path('success/<int:pk>/', views.success_view, name='success'),
    path('all/', views.submission_list, name='list'),
]
