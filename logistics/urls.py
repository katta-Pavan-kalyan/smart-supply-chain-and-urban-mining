
from django.urls import path
from logistics import views

urlpatterns = [
    path('', views.shipment_list, name='shipment_list'),
    path('add/', views.add_shipment, name='add_shipment'),
    path('edit/<int:id>/', views.edit_shipment, name='edit_shipment'),
    path('delete/<int:id>/', views.delete_shipment, name='delete_shipment'),
]


