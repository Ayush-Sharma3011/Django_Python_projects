from django.urls import path
from . import views

app_name = 'p01_student_info'

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('students/', views.student_list, name='student_list'),
    path('student/<int:roll_no>/', views.student_detail, name='student_detail'),
]
