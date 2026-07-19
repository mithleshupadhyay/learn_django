from django.shortcuts import render

from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from api.models import Company, Employee
from api.serializers import CompanySerializer, EmployeeSerializer

# Create your views here.

class CompanyViewSet(viewsets.ModelViewSet):

    queryset = Company.objects.all()
    serializer_class = CompanySerializer

    # For employees belonging to one company
    @action(detail=True, methods=["get"])
    def employees(self, request, pk=None):

        try:
            company = Company.objects.get(pk=pk)
            employees = Employee.objects.filter(company=company)
            serializer = EmployeeSerializer(
                employees,
                many=True,
                context={
                    "request": request,
                },
            )
            return Response(serializer.data)
        
        except Company.DoesNotExist:
            return Response(
                {
                    "message": "Company does not exist."
                },
                status=404,
            )

class EmployeeViewSet(viewsets.ModelViewSet):

    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer