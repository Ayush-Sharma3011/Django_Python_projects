from django.urls import path
from . import views

app_name = 'q08_equipment_desk'

urlpatterns = [
    path('', views.equipment_list, name='list'),
    path('item/<int:pk>/', views.equipment_detail, name='detail'),
    path('borrow/', views.request_borrow, name='borrow'),
    path('borrow/<int:pk>/', views.request_borrow, name='borrow_item'),
    path('my/', views.my_history, name='my_history'),
    path('staff/', views.lab_staff_desk, name='staff'),
    path('status/<int:pk>/<str:status>/', views.update_status, name='update_status'),
]
