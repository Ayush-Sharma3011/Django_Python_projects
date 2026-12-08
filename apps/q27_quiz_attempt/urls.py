from django.urls import path
from . import views

app_name = 'q27_quiz_attempt'

urlpatterns = [
    path('', views.quiz_list, name='list'),
    path('quiz/<int:pk>/', views.quiz_detail, name='detail'),
    path('take/', views.take_quiz, name='take'),
    path('take/<int:pk>/', views.take_quiz, name='take_quiz'),
    path('my/', views.my_attempts, name='my_attempts'),
    path('instructor/', views.instructor_review, name='instructor'),
]
