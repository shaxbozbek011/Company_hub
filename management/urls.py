from django.urls import path
from .views import CompanyListCreate, CompanyDetail, EmployeeListCreate, EmployeeDetail

urlpatterns = [
    # Kompaniyalar
    path('companies/', CompanyListCreate.as_view()),
    path('companies/<int:pk>/', CompanyDetail.as_view()),

    # Xodimlar
    path('employees/', EmployeeListCreate.as_view()),
    path('employees/<int:pk>/', EmployeeDetail.as_view()),
]