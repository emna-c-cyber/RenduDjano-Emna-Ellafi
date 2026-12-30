from django import forms

from .models import Appointment


class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ('doctor', 'patient', 'appointment_date', 'duration_minutes', 'status', 'reason', 'prescription')
        widgets = {
            'appointment_date': forms.DateTimeInput(
                attrs={'type': 'datetime-local'},
                format='%Y-%m-%dT%H:%M',
            ),
            'reason': forms.Textarea(attrs={'rows': 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Pour que le champ datetime-local du navigateur soit bien relu par Django.
        self.fields['appointment_date'].input_formats = ['%Y-%m-%dT%H:%M']
