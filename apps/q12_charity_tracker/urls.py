from django.urls import path
from . import views

app_name = 'q12_charity_tracker'

urlpatterns = [
    path('', views.campaign_list, name='list'),
    path('campaign/<int:pk>/', views.campaign_detail, name='detail'),
    path('pledge/', views.make_pledge, name='pledge'),
    path('pledge/<int:pk>/', views.make_pledge, name='pledge_campaign'),
    path('my/', views.my_pledges, name='my_pledges'),
]
