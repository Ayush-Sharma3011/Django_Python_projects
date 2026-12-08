from django.urls import path
from . import views

app_name = 'q17_art_gallery'

urlpatterns = [
    path('', views.artwork_list, name='list'),
    path('artwork/<int:pk>/', views.artwork_detail, name='detail'),
    path('submit/', views.submit_artwork, name='submit'),
    path('editor/', views.editor_desk, name='editor'),
    path('artwork/<int:pk>/approve/', views.approve_artwork, name='approve'),
]
