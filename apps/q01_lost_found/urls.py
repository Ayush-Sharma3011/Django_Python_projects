from django.urls import path
from . import views

app_name = 'q01_lost_found'

urlpatterns = [
    path('', views.item_list, name='list'),
    path('item/<int:pk>/', views.item_detail, name='detail'),
    path('new/', views.report_lost, name='report_lost'),
    path('my/', views.my_reports, name='my_reports'),
    path('set-preference/', views.set_preference, name='set_preference'),
]
