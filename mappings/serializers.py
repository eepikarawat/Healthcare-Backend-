from rest_framework import serializers
from .models import PatientDoctorMapping
from patients.serializers import PatientSerializer
from doctors.serializers import DoctorSerializer


class PatientDoctorMappingSerializer(serializers.ModelSerializer):
    """Serializer for PatientDoctorMapping model"""
    patient = PatientSerializer(read_only=True)
    doctor = DoctorSerializer(read_only=True)
    assigned_by = serializers.ReadOnlyField(source='assigned_by.email')
    
    class Meta:
        model = PatientDoctorMapping
        fields = [
            'id', 'patient', 'doctor', 'assigned_by', 'assigned_date',
            'notes', 'is_active'
        ]
        read_only_fields = ['id', 'assigned_by', 'assigned_date']


class PatientDoctorMappingCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating PatientDoctorMapping"""
    class Meta:
        model = PatientDoctorMapping
        fields = ['patient', 'doctor', 'notes']


class PatientDoctorMappingListSerializer(serializers.ModelSerializer):
    """Serializer for listing PatientDoctorMapping with patient and doctor details"""
    patient_name = serializers.CharField(source='patient.name', read_only=True)
    doctor_name = serializers.CharField(source='doctor.name', read_only=True)
    doctor_specialization = serializers.CharField(source='doctor.specialization', read_only=True)
    
    class Meta:
        model = PatientDoctorMapping
        fields = [
            'id', 'patient_name', 'doctor_name', 'doctor_specialization',
            'assigned_date', 'notes', 'is_active'
        ]
