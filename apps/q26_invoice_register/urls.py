from django.urls import path
from . import views

app_name = 'q26_invoice_register'

urlpatterns = [
    path('', views.invoice_list, name='list'),
    path('invoice/<int:pk>/', views.invoice_detail, name='detail'),
    path('payment/new/', views.record_payment, name='payment_new'),
    path('payment/new/<int:pk>/', views.record_payment, name='payment_invoice'),
]
