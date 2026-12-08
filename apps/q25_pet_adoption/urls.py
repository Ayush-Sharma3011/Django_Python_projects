from django.urls import path
from . import views

app_name = 'q25_pet_adoption'

urlpatterns = [
    path('', views.animal_list, name='list'),
    path('animal/<int:pk>/', views.animal_detail, name='detail'),
    path('adopt/', views.submit_enquiry, name='adopt'),
    path('adopt/<int:pk>/', views.submit_enquiry, name='adopt_animal'),
    path('my/', views.my_enquiries, name='my_enquiries'),
    path('staff/', views.staff_animal_desk, name='staff'),
    path('animal/<int:pk>/toggle/', views.toggle_adopted, name='toggle_adopted'),
]
