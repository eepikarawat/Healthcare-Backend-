from django.contrib import admin
from .models import Doctor


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    """Admin configuration for Doctor model"""
    list_display = ['name', 'specialization', 'license_number', 'phone_number', 'email', 'experience_years', 'created_by', 'created_at']
    list_filter = ['specialization', 'experience_years', 'created_at', 'created_by']
    search_fields = ['name', 'email', 'phone_number', 'license_number']
    readonly_fields = ['created_at', 'updated_at']
    ordering = ['-created_at']
    
    fieldsets = (
        ('Personal Information', {
            'fields': ('name', 'specialization', 'license_number', 'phone_number', 'email')
        }),
        ('Professional Information', {
            'fields': ('address', 'experience_years')
        }),
        ('System Information', {
            'fields': ('created_by', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
