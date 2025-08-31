from rest_framework import serializers
from .models import Patient


class PatientSerializer(serializers.ModelSerializer):
    """Serializer for Patient model"""
    created_by = serializers.ReadOnlyField(source='created_by.email')
    
    class Meta:
        model = Patient
        fields = [
            'id', 'name', 'date_of_birth', 'gender', 'phone_number', 
            'email', 'address', 'medical_history', 'created_by', 
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_by', 'created_at', 'updated_at']


class PatientCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating Patient"""
    class Meta:
        model = Patient
        fields = [
            'name', 'date_of_birth', 'gender', 'phone_number', 
            'email', 'address', 'medical_history'
        ]
