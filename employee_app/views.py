from rest_framework.views import APIView
from rest_framework.response import Response
from .models import *
from .serializers import *
from rest_framework.permissions import IsAuthenticated


class Newempdata(APIView):
    def post(self,request):
        newdata1=Employeeserializers(data=request.data)
        if newdata1.is_valid():
            newdata1.save()
            return Response("data is stored through serializer")
        else:
            return Response("data is iinvalid")
        
    # def get(self,request):
    #     all_data1= Employee_db.objects.all()
    #     data_serial=Employeeserializers(all_data1,many=True).data
    #     return Response(data_serial)
    
    def get(self,request,id):
        select_data=Employee_db.objects.get(id =id)
        data_serial=Employeeserializers(select_data).data
        return Response(data_serial)
    
    def patch(self,request,id):
        selected_data= Employee_db.objects.get(id =id)
        data_serial=Employeeserializers(selected_data,data = request.data)
        
        if data_serial.is_valid():
            data_serial.save()
            return Response("data is updated")
        else:
            return Response("data is invalid")

class Employeedata(APIView):
    permission_classes = [IsAuthenticated]
    def post(self,request):
        print(request.data)
        emp_data1 = Employee_db(employee_name=request.data["employee_name"],
                                employee_address=request.data["employee_address"],employee_mobile=request.data["employee_mobile"],
                                employee_department=request.data["employee_department"],)
        emp_data1.save()
        return Response("your data has been stored succsessfully")
    
    def get(self,request):
        all_data = Employee_db.objects.all()
        
        all_list = []
        
        for i in all_data:
            dictionary_formet = {
                "employee_name" : i.employee_name,
                "employee_address" : i.employee_address,
                "employee_mobile" : i.employee_mobile,
                "employee_department" : i.employee_department
            }
            
            all_list.append(dictionary_formet)
            
        return Response(all_list)
    
    # def get(self,request,id):
        
    #     data_by_id = Employee_db.objects.get(id=id)
        
    #     list_data = []
        
    #     dictionary_formet = {
    #         "employee_name" : data_by_id.employee_name,
    #         "employee_address" : data_by_id.employee_address,
    #         "employee_mobile" : data_by_id.employee_mobile,
    #         "employee_department" : data_by_id.employee_department
    #     }
        
    #     list_data.append(dictionary_formet)
        
    #     return Response(list_data)

    def get(self,request,id=None):
        
        if id is not None:
            
        
            data_by_id = Employee_db.objects.get(id=id)
        
            list_data = []
        
            dictionary_formet = {
                
                "employee_name" : data_by_id.employee_name,
                "employee_address" : data_by_id.employee_address,
                "employee_mobile" : data_by_id.employee_mobile,
                "employee_department" : data_by_id.employee_department
            }
        
            list_data.append(dictionary_formet)
        
        else:
            data_by_id = Employee_db.objects.all()
        
            list_data = []
        
            for i in data_by_id:
                dictionary_formet = {
                    "employee_name" : i.employee_name,
                    "employee_address" : i.employee_address,
                    "employee_mobile" : i.employee_mobile,
                    "employee_department" : i.employee_department
                }
            
                list_data.append(dictionary_formet)
        
        return Response(list_data)
    
    # def  put(self,request,id):
        
    #     updated_data =  Employee_db.objects.filter(id=id)
        
    #     updated_data.update(employee_name=request.data["employee_name"],
    #                         employee_address=request.data["employee_address"],
    #                         employee_mobile=request.data["employee_mobile"],
    #                         employee_department=request.data["employee_department"],) 
    #     return Response("your data updated successfully")
    
    
    
    def  patch(self,request,id):
        
        updated_data =  Employee_db.objects.filter(id=id)
        
        updated_data.update(employee_name=request.data["employee_name"],
                            employee_address=request.data["employee_address"],
                            employee_mobile=request.data["employee_mobile"],
                            employee_department=request.data["employee_department"],) 
        return Response("your data updated successfully")

    
    def delete(self,request,id):
        delete_record =  Employee_db.objects.get(id=id)
        
        delete_record.delete()
        
        return Response("your data is successfully deleted")

   