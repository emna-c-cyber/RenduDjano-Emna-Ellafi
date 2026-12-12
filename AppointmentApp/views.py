from django.shortcuts import render, redirect, get_object_or_404

from .models import Appointment
from .forms import AppointmentForm


def welcome(request):
    return render(request, 'appointment/welcome.html')


def appointment_list(request):
    appointments = Appointment.objects.select_related('doctor', 'patient').all()
    return render(request, 'appointment/appointment_list.html', {'appointments': appointments})


def appointment_details(request, pk):
    appointment = get_object_or_404(Appointment, id=pk)
    return render(request, 'appointment/appointment_details.html', {'appointment': appointment})


def appointment_create(request):
    form = AppointmentForm()
    if request.method == 'POST':
        form = AppointmentForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('appointment:appointment_list')
    return render(request, 'form.html', {'form': form, 'title': 'Ajouter un rendez-vous'})


def appointment_update(request, pk):
    appointment = get_object_or_404(Appointment, id=pk)
    form = AppointmentForm(instance=appointment)
    if request.method == 'POST':
        form = AppointmentForm(request.POST, request.FILES, instance=appointment)
        if form.is_valid():
            form.save()
            return redirect('appointment:appointment_list')
    return render(request, 'form.html', {'form': form, 'title': 'Modifier le rendez-vous'})


def appointment_delete(request, pk):
    appointment = get_object_or_404(Appointment, id=pk)
    appointment.delete()
    return redirect('appointment:appointment_list')
