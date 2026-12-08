from django.urls import path
from . import views

app_name = 'q09_course_enquiry'

urlpatterns = [
    path('', views.course_list, name='list'),
    path('course/<int:pk>/', views.course_detail, name='detail'),
    path('enquire/', views.submit_enquiry, name='enquire'),
    path('enquire/<int:pk>/', views.submit_enquiry, name='enquire_course'),
    path('staff/', views.staff_enquiry_list, name='staff_list'),
]
