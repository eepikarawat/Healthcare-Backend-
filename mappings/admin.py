from django.contrib import admin
from .models import PatientDoctorMapping


@admin.register(PatientDoctorMapping)
class PatientDoctorMappingAdmin(admin.ModelAdmin):
    """Admin configuration for PatientDoctorMapping model"""
    list_display = ['patient', 'doctor', 'assigned_by', 'assigned_date', 'is_active']
    list_filter = ['is_active', 'assigned_date', 'assigned_by']
    search_fields = ['patient__name', 'doctor__name', 'assigned_by__email']
    readonly_fields = ['assigned_date']
    ordering = ['-assigned_date']
    
    fieldsets = (
        ('Mapping Information', {
            'fields': ('patient', 'doctor', 'is_active')
        }),
        ('Additional Information', {
            'fields': ('notes',)
        }),
        ('System Information', {
            'fields': ('assigned_by', 'assigned_date'),
            'classes': ('collapse',)
        }),
    )
