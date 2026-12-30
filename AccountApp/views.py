from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView

from .models import Doctor, Patient, Specialty
from .forms import DoctorForm, PatientForm, SpecialtyForm, InscriptionPatientForm
from django.contrib.auth import login



def inscription (request):
    if request.user.is_authenticated:
        return redirect('account:doctors_list')
    if request.method == 'POST':
        form =InscriptionPatientForm(request.POST)
        if form.is_valid():

            patient = form.save()
            login(request, patient.user_ptr)
            return redirect('account:doctors_list')
    else:
        form = InscriptionPatientForm()
    return render(request, 'register.html', {'form': form})
    


def doctors_list(request):
    doctors = Doctor.objects.all()
    return render(request, 'doctor/doctors_list.html', {'doctors': doctors})


class DoctorListView(ListView):
    model = Doctor
    template_name = 'doctor/doctors_list.html'
    context_object_name = 'doctors'


def doctor_details(request, pk):
    doctor = get_object_or_404(Doctor, id=pk)
    return render(request, 'doctor/doctor_details.html', {'doctor': doctor})


class DoctorDetailsView(DetailView):
    model = Doctor
    template_name = 'doctor/doctor_details.html'
    context_object_name = 'doctor'


class DoctorCreateView(CreateView):
    model = Doctor
    form_class = DoctorForm
    template_name = 'doctor/doctor_form.html'
    success_url = reverse_lazy('account:doctors_list')


def doctor_update(request, pk):
    doctor = get_object_or_404(Doctor, id=pk)
    form = DoctorForm(instance=doctor)
    if request.method == 'POST':
        form = DoctorForm(request.POST, instance=doctor)
        if form.is_valid():
            form.save()
            return redirect('account:doctors_list')
    return render(request, 'doctor/doctor_form.html', {'form': form})


def doctor_delete(request, pk):
    doctor = get_object_or_404(Doctor, id=pk)
    doctor.delete()
    return redirect('account:doctors_list')


def patients_list(request):
    patients = Patient.objects.all()
    return render(request, 'patient/patients_list.html', {'patients': patients})


class PatientListView(ListView):
    model = Patient
    template_name = 'patient/patients_list.html'
    context_object_name = 'patients'


def patient_details(request, pk):
    patient = get_object_or_404(Patient, id=pk)
    return render(request, 'patient/patient_details.html', {'patient': patient})


def patient_create(request):
    form = PatientForm()
    if request.method == 'POST':
        form = PatientForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('account:patients_list')
    return render(request, 'form.html', {'form': form, 'title': 'Ajouter un patient'})


def patient_update(request, pk):
    patient = get_object_or_404(Patient, id=pk)
    form = PatientForm(instance=patient)
    if request.method == 'POST':
        form = PatientForm(request.POST, instance=patient)
        if form.is_valid():
            form.save()
            return redirect('account:patients_list')
    return render(request, 'form.html', {'form': form, 'title': 'Modifier le patient'})


def patient_delete(request, pk):
    patient = get_object_or_404(Patient, id=pk)
    patient.delete()
    return redirect('account:patients_list')


def specialty_list(request):
    specialties = Specialty.objects.all()
    return render(request, 'specialty/specialties.html', {'specialties': specialties})


def specialty_create(request):
    form = SpecialtyForm()
    if request.method == 'POST':
        form = SpecialtyForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('account:specialty_list')
    return render(request, 'form.html', {'form': form, 'title': 'Ajouter une spécialité'})


def specialty_update(request, pk):
    specialty = get_object_or_404(Specialty, id=pk)
    form = SpecialtyForm(instance=specialty)
    if request.method == 'POST':
        form = SpecialtyForm(request.POST, instance=specialty)
        if form.is_valid():
            form.save()
            return redirect('account:specialty_list')
    return render(request, 'form.html', {'form': form, 'title': 'Modifier la spécialité'})


def specialty_delete(request, pk):
    specialty = get_object_or_404(Specialty, id=pk)
    specialty.delete()
    return redirect('account:specialty_list')
