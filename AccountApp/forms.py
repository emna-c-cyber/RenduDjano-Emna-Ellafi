from django import forms

from .models import Doctor, Patient, Specialty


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
