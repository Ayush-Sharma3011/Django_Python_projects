from django.urls import path
from . import views

app_name = 'portal'

urlpatterns = [
    path('', views.home, name='home'),
    path('accounts/register/', views.register_user, name='register'),
    path('seed-demo-data/', views.seed_data_view, name='seed_demo_data'),
]
