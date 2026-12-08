from django.urls import path
from . import views

app_name = 'q20_research_paper'

urlpatterns = [
    path('', views.paper_list, name='list'),
    path('paper/<int:pk>/', views.paper_detail, name='detail'),
    path('submit/', views.submit_paper, name='submit'),
    path('my/', views.my_papers, name='my_papers'),
]
