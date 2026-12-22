
from django.urls import path
from . import views

urlpatterns = [
    path('', views.customer_request_list, name='customer_request_list'),

    path('add/', views.add_customer_request, name='add_customer_request'),

    path('edit/<int:id>/', views.edit_customer_request, name='edit_customer_request'),

    path('delete/<int:id>/', views.delete_customer_request, name='delete_customer_request'),
]
