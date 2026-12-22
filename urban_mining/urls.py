
from django.urls import path
from . import views

urlpatterns = [
    path('', views.ewaste_list, name='ewaste_list'),

    path('add/', views.add_ewaste, name='add_ewaste'),

    path('edit/<int:id>/', views.edit_ewaste, name='edit_ewaste'),

    path('delete/<int:id>/', views.delete_ewaste, name='delete_ewaste'),
]
