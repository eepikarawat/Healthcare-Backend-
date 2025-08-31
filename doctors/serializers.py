from rest_framework import serializers
from .models import Doctor


class DoctorSerializer(serializers.ModelSerializer):
    """Serializer for Doctor model"""
    created_by = serializers.ReadOnlyField(source='created_by.email')
    
    class Meta:
        model = Doctor
        fields = [
            'id', 'name', 'specialization', 'license_number', 'phone_number',
            'email', 'address', 'experience_years', 'created_by',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_by', 'created_at', 'updated_at']


class DoctorCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating Doctor"""
    class Meta:
        model = Doctor
        fields = [
            'name', 'specialization', 'license_number', 'phone_number',
            'email', 'address', 'experience_years'
        ]
