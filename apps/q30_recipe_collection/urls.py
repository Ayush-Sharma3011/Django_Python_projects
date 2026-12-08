from django.urls import path
from . import views

app_name = 'q30_recipe_collection'

urlpatterns = [
    path('', views.recipe_list, name='list'),
    path('recipe/<int:pk>/', views.recipe_detail, name='detail'),
    path('new/', views.submit_recipe, name='submit'),
    path('my/', views.my_recipes, name='my_recipes'),
]
