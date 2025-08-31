from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from .models import Doctor
from .serializers import DoctorSerializer, DoctorCreateSerializer


class DoctorListCreateView(generics.ListCreateAPIView):
    """View for listing and creating doctors"""
    permission_classes = [IsAuthenticated]
    queryset = Doctor.objects.all()
    
    def get_serializer_class(self):
        if self.request.method == 'POST':
            return DoctorCreateSerializer
        return DoctorSerializer
    
    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)
    
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        
        # Return the created doctor with full details
        doctor_serializer = DoctorSerializer(serializer.instance)
        return Response({
            'message': 'Doctor created successfully',
            'doctor': doctor_serializer.data
        }, status=status.HTTP_201_CREATED)


class DoctorDetailView(generics.RetrieveUpdateDestroyAPIView):
    """View for retrieving, updating and deleting a doctor"""
    permission_classes = [IsAuthenticated]
    queryset = Doctor.objects.all()
    serializer_class = DoctorSerializer
    
    def get_serializer_class(self):
        if self.request.method in ['PUT', 'PATCH']:
            return DoctorCreateSerializer
        return DoctorSerializer
    
    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        
        # Return the updated doctor with full details
        doctor_serializer = DoctorSerializer(serializer.instance)
        return Response({
            'message': 'Doctor updated successfully',
            'doctor': doctor_serializer.data
        })
    
    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        self.perform_destroy(instance)
        return Response({
            'message': 'Doctor deleted successfully'
        }, status=status.HTTP_204_NO_CONTENT)
