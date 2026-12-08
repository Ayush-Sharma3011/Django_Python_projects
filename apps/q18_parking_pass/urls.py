from django.urls import path
from . import views

app_name = 'q18_parking_pass'

urlpatterns = [
    path('', views.zone_list, name='list'),
    path('zone/<int:pk>/', views.zone_detail, name='detail'),
    path('request/', views.request_pass, name='request_pass'),
    path('request/<int:pk>/', views.request_pass, name='request_zone_pass'),
    path('my/', views.my_passes, name='my_passes'),
    path('security/', views.security_desk, name='security'),
]
