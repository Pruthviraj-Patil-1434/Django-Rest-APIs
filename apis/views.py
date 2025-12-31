from django.shortcuts import render
from rest_framework import viewsets
from apis.models import Company,Employee
from apis.serilizers import CompanySerializer,EmployeeSerilizer
from rest_framework.decorators import action
from rest_framework.response import Response
# Create your views here.

#Viewset
class CompanyViewSet(viewsets.ModelViewSet):
    queryset=Company.objects.all()
    serializer_class=CompanySerializer

    @action(detail=True,methods=['get'])
    def employees(self,request,pk=None):
        try :
            company=Company.objects.get(pk=pk)
            emps=Employee.objects.filter(company=company)
            emps_serlize=EmployeeSerilizer(emps,many=True,context={'request':request})
            return Response(emps_serlize.data)
        except Exception as e :
            print(e)
            return Response({
                'message':"Company Doesnt Exist"
            })
        

class EmployeeViewSet(viewsets.ModelViewSet):
    queryset=Employee.objects.all()
    serializer_class=EmployeeSerilizer