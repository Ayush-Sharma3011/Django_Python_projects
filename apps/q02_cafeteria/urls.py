from django.urls import path
from . import views

app_name = 'q02_cafeteria'

urlpatterns = [
    path('', views.menu_list, name='list'),
    path('item/<int:pk>/', views.item_detail, name='detail'),
    path('feedback/new/', views.submit_feedback, name='submit_feedback'),
    path('feedback/new/<int:item_pk>/', views.submit_feedback, name='submit_item_feedback'),
    path('my/', views.my_feedback, name='my_feedback'),
    path('feedback/<int:pk>/delete/', views.delete_feedback, name='delete_feedback'),
]
