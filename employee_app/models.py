from django.db import models

# Create your models here.

class Employee_db(models.Model):
    
    employee_name = models.CharField(max_length=50,null=True)
    employee_address = models.CharField(max_length=50,null=True)
    employee_mobile = models.IntegerField(default =0)
    employee_department = models.CharField(max_length=50,null=True)
    
    def __str__(self):
        return self.employee_name