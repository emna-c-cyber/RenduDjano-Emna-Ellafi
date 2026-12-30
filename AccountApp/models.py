from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError
from django.core.validators import MinLengthValidator, RegexValidator
from django.db import models
from django.utils import timezone


def validate_past_date(value):
    if value >= timezone.localdate():
        raise ValidationError(
            "La date de naissance doit être antérieure à la date du jour.",
            code='future_date',
        )


class User(AbstractUser):
    pass


class Specialty(models.Model):
    name = models.CharField('Nom', max_length=100, unique=True)

    class Meta:
        verbose_name = 'Spécialité'
        verbose_name_plural = 'Spécialités'
        ordering = ['name']

    def __str__(self):
        return self.name


class Doctor(User):
    license_number = models.CharField(
        "Numéro d'inscription à l'ordre",
        max_length=6,
        unique=True,
        validators=[MinLengthValidator(6)],
    )
    specialties = models.ManyToManyField(
        Specialty,
        related_name='doctors',
        blank=True,
        verbose_name='Spécialités',
    )

    class Meta:
        verbose_name = 'Médecin'
        verbose_name_plural = 'Médecins'

    def __str__(self):
        return f'Dr {self.get_full_name() or self.username}'


class Patient(User):
    national_id = models.CharField(
        'CIN',
        max_length=8,
        unique=True,
        validators=[RegexValidator(r'^\d{8}$', 'Le CIN doit contenir exactement 8 chiffres.')],
    )
    phone = models.CharField(
        'Téléphone',
        max_length=8,
        validators=[RegexValidator(r'^\d{8}$', 'Le téléphone doit contenir exactement 8 chiffres.')],
    )
    birth_date = models.DateField(
        'Date de naissance',
        validators=[validate_past_date],
    )

    class Meta:
        verbose_name = 'Patient'
        verbose_name_plural = 'Patients'

    def __str__(self):
        return self.get_full_name() or self.username
