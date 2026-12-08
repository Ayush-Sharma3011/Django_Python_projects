from django.urls import path
from . import views

app_name = 'p03_student_management'

urlpatterns = [
    path('', views.student_list, name='list'),
    path('student/<int:pk>/', views.student_detail, name='detail'),
    path('student/new/', views.student_create, name='create'),
    path('departments/', views.department_list, name='departments'),
]
