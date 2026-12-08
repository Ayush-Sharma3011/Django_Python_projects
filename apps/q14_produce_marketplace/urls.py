from django.urls import path
from . import views

app_name = 'q14_produce_marketplace'

urlpatterns = [
    path('', views.produce_list, name='list'),
    path('item/<int:pk>/', views.produce_detail, name='detail'),
    path('buy/', views.submit_enquiry, name='enquire'),
    path('buy/<int:pk>/', views.submit_enquiry, name='enquire_item'),
    path('my/', views.my_enquiries, name='my_enquiries'),
]
