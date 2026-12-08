from django.urls import path
from . import views

app_name = 'q23_language_journal'

urlpatterns = [
    path('', views.journal_list, name='list'),
    path('word/<int:pk>/', views.journal_detail, name='detail'),
    path('new/', views.add_entry, name='new'),
]
