from django.urls import path

from . import views

app_name = 'appointment'

urlpatterns = [
    path('', views.welcome, name='welcome'),
    path('list/', views.appointment_list, name='appointment_list'),
    path('add/', views.appointment_create, name='appointment_create'),
    path('details/<int:pk>/', views.appointment_details, name='appointment_details'),
    path('update/<int:pk>/', views.appointment_update, name='appointment_update'),
    path('delete/<int:pk>/', views.appointment_delete, name='appointment_delete'),
]
