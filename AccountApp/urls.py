
from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView
from .views import *

app_name = 'account'

urlpatterns = [
    # Authentification
    path('login/', LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path("register/", inscription, name="register"),
    # Doctors
    path('list/', doctors_list, name='doctors_list'),
    path('listView/', DoctorListView.as_view(), name='doctor_list_view'),
    path('details/<int:pk>/', doctor_details, name='doctor_details'),
    path('detailsView/<int:pk>/', DoctorDetailsView.as_view(), name='doctor_details_view'),
    path('doctors/add/', DoctorCreateView.as_view(), name='doctor_create'),
    path('doctors/update/<int:pk>/', doctor_update, name='doctor_update'),
    path('doctors/delete/<int:pk>/', doctor_delete, name='doctor_delete'),

    # Patients
    path('patients/', patients_list, name='patients_list'),
    path('patientsListView/', PatientListView.as_view(), name='patient_list_view'),
    path('patients/details/<int:pk>/', patient_details, name='patient_details'),
    path('patients/add/', patient_create, name='patient_create'),
    path('patients/update/<int:pk>/', patient_update, name='patient_update'),
    path('patients/delete/<int:pk>/', patient_delete, name='patient_delete'),

    # Specialties
    path('specialties/', specialty_list, name='specialty_list'),
    path('specialties/add/', specialty_create, name='specialty_create'),
    path('specialties/update/<int:pk>/', specialty_update, name='specialty_update'),
    path('specialties/delete/<int:pk>/', specialty_delete, name='specialty_delete'),
]
