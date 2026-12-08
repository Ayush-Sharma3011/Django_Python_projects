from django.urls import path
from . import views

app_name = 'q06_travel_package'

urlpatterns = [
    path('', views.package_list, name='list'),
    path('package/<int:pk>/', views.package_detail, name='detail'),
    path('new/', views.create_package, name='create'),
]
