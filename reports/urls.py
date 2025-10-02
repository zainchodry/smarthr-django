from django.urls import path
from . import views

urlpatterns = [
    path("employee/", views.employee_report, name="employee_report"),
    path("admin/", views.admin_report, name="admin_report"),
]
