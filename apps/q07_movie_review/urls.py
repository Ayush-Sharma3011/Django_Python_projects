from django.urls import path
from . import views

app_name = 'q07_movie_review'

urlpatterns = [
    path('', views.film_list, name='list'),
    path('film/<int:pk>/', views.film_detail, name='detail'),
    path('film/<int:pk>/review/', views.add_review, name='add_review'),
    path('my/', views.my_reviews, name='my_reviews'),
    path('review/<int:pk>/delete/', views.delete_review, name='delete_review'),
]
