from django.urls import path
from .views import *
from rest_framework_simplejwt.views import TokenObtainPairView,TokenRefreshView

urlpatterns = [
    path("empdetails/",Employeedata.as_view()),
    path("empdetails/<int:id>/",Employeedata.as_view()),
    path("storedata1/",Newempdata.as_view()),
    path("storedata1/<int:id>/",Newempdata.as_view()),
    path("access/",TokenObtainPairView.as_view()),
    path("refresh/",TokenRefreshView.as_view()),
]