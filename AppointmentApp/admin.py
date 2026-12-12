from datetime import timedelta

from django.contrib import admin
from django.utils import timezone

from .models import Appointment


class PeriodFilter(admin.SimpleListFilter):
    title = 'période'
    parameter_name = 'period'

    def lookups(self, request, model_admin):
        return [
            ('today', "Aujourd'hui"),
            ('week', 'Cette semaine'),
            ('upcoming', 'À venir'),
            ('past', 'Passés'),
        ]

    def queryset(self, request, queryset):
        now = timezone.now()
        today = timezone.localdate()
        value = self.value()
        if value == 'today':
            return queryset.filter(appointment_date__date=today)
        if value == 'week':
            start = today - timedelta(days=today.weekday())
            return queryset.filter(
                appointment_date__date__gte=start,
                appointment_date__date__lte=start + timedelta(days=6),
            )
        if value == 'upcoming':
            return queryset.filter(appointment_date__gt=now)
        if value == 'past':
            return queryset.filter(appointment_date__lte=now)
        return queryset


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('appointment_date', 'doctor', 'patient', 'status', 'duration_minutes')
    list_filter = (PeriodFilter, 'status', 'doctor')
    search_fields = ('patient__last_name', 'patient__first_name', 'doctor__last_name', 'reason')
    date_hierarchy = 'appointment_date'
    list_select_related = ('doctor', 'patient')

    def get_readonly_fields(self, request, obj=None):
        readonly = ['created_at', 'updated_at']
        if obj:
            readonly += ['doctor', 'patient']
        return readonly