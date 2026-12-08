from django.urls import path
from . import views

app_name = 'q28_laundry_service'

urlpatterns = [
    path('', views.service_list, name='list'),
    path('service/<int:pk>/', views.service_detail, name='detail'),
    path('order/', views.place_order, name='order'),
    path('order/<int:pk>/', views.place_order, name='order_service'),
    path('my/', views.my_orders, name='my_orders'),
    path('staff/', views.staff_orders, name='staff'),
]
