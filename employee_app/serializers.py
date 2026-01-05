from rest_framework.serializers import ModelSerializer
from .models import *

class Employeeserializers(ModelSerializer):
    
    class Meta:
        model = Employee_db
        fields = "__all__"
    