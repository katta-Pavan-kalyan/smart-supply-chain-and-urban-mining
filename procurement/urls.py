
from django.urls import path
from . import views

urlpatterns = [
    path('', views.procurement_list, name='procurement_list'),

    path('add/', views.add_procurement, name='add_procurement'),

    path('edit/<int:id>/', views.edit_procurement, name='edit_procurement'),

    path('delete/<int:id>/', views.delete_procurement, name='delete_procurement'),
]
