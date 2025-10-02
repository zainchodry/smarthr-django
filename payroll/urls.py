from django.urls import path
from . import views




urlpatterns = [
    path("set/<int:user_id>/", views.set_salary, name="set_salary"),
    path("generate/<int:user_id>/", views.generate_payroll, name="generate_payroll"),
    path("list/", views.payroll_list, name="payroll_list"),
]
