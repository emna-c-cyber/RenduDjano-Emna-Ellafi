from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import Doctor, Patient, Specialty

class InscriptionPatientForm(UserCreationForm):
    class Meta:
        model = Patient
        fields = ('username', 'national_id', 'first_name', 'last_name', 'email', 'phone', 'birth_date')
        labels = {"phone": "num.tel"}
        widgets = {'birth_date': forms.DateInput(attrs={'type': 'date'})}

class DoctorForm(forms.ModelForm):
    class Meta:
        model = Doctor
        # username est obligatoire (hérité de User) : indispensable pour enregistrer.
        fields = ('username', 'license_number', 'first_name', 'last_name', 'email', 'specialties')


class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = ('username', 'first_name', 'last_name', 'email', 'national_id', 'phone', 'birth_date')
        widgets = {
            'birth_date': forms.DateInput(attrs={'type': 'date'}),
        }


class SpecialtyForm(forms.ModelForm):
    class Meta:
        model = Specialty
        fields = ('name',)
