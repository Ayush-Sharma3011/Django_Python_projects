from django.urls import path
from . import views

app_name = 'q11_sports_inventory'

urlpatterns = [
    path('', views.equipment_list, name='list'),
    path('item/<int:pk>/', views.equipment_detail, name='detail'),
    path('maintenance/new/', views.add_maintenance, name='maintenance_new'),
    path('maintenance/new/<int:pk>/', views.add_maintenance, name='maintenance_item'),
    path('maintenance/logs/', views.maintenance_log, name='maintenance_logs'),
]
