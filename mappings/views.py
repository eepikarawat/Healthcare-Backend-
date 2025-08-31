from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from .models import PatientDoctorMapping
from .serializers import (
    PatientDoctorMappingSerializer, 
    PatientDoctorMappingCreateSerializer,
    PatientDoctorMappingListSerializer
)


class MappingListCreateView(generics.ListCreateAPIView):
    """View for listing and creating patient-doctor mappings"""
    permission_classes = [IsAuthenticated]
    queryset = PatientDoctorMapping.objects.all()
    
    def get_serializer_class(self):
        if self.request.method == 'POST':
            return PatientDoctorMappingCreateSerializer
        return PatientDoctorMappingListSerializer
    
    def perform_create(self, serializer):
        serializer.save(assigned_by=self.request.user)
    
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        
        # Return the created mapping with full details
        mapping_serializer = PatientDoctorMappingSerializer(serializer.instance)
        return Response({
            'message': 'Doctor assigned to patient successfully',
            'mapping': mapping_serializer.data
        }, status=status.HTTP_201_CREATED)


class MappingDetailView(generics.RetrieveUpdateDestroyAPIView):
    """View for retrieving, updating and deleting a patient-doctor mapping"""
    permission_classes = [IsAuthenticated]
    queryset = PatientDoctorMapping.objects.all()
    serializer_class = PatientDoctorMappingSerializer
    
    def get_serializer_class(self):
        if self.request.method in ['PUT', 'PATCH']:
            return PatientDoctorMappingCreateSerializer
        return PatientDoctorMappingSerializer
    
    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        
        # Return the updated mapping with full details
        mapping_serializer = PatientDoctorMappingSerializer(serializer.instance)
        return Response({
            'message': 'Mapping updated successfully',
            'mapping': mapping_serializer.data
        })
    
    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        self.perform_destroy(instance)
        return Response({
            'message': 'Doctor removed from patient successfully'
        }, status=status.HTTP_204_NO_CONTENT)


class PatientDoctorsView(generics.ListAPIView):
    """View for getting all doctors assigned to a specific patient"""
    permission_classes = [IsAuthenticated]
    serializer_class = PatientDoctorMappingListSerializer
    
    def get_queryset(self):
        patient_id = self.kwargs.get('patient_id')
        return PatientDoctorMapping.objects.filter(patient_id=patient_id, is_active=True)
