from django.urls import path
from . import views

app_name = 'q15_digital_noticeboard'

urlpatterns = [
    path('', views.notice_list, name='list'),
    path('notice/<int:pk>/', views.notice_detail, name='detail'),
    path('publish/', views.publish_notice, name='publish'),
]
