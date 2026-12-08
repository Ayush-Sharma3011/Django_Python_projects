from django.urls import path, re_path
from . import views


urlpatterns = [
    path('hello/', views.hello),
    path('student/<int:roll_no>/', views.student),
    re_path(r'^date/(?P<day>\d{1,2})/(?P<month>\d{1,2})/(?P<year>\d{4})/$', views.date_view),
    # re_path(r'^operation/(?P<operation>\d{a-zA-z})/(?P<number>)')
]