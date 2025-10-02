from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import SalaryStructure, PayrollRecord
from .forms import SalaryForm
from django.utils import timezone



@login_required
def set_salary(request, user_id):
    if request.user.role not in ["admin", "hr"]:
        return redirect("payroll_list")

    salary, created = SalaryStructure.objects.get_or_create(user_id=user_id)
    if request.method == "POST":
        form = SalaryForm(request.POST, instance=salary)
        if form.is_valid():
            form.save()
            return redirect("payroll_list")
    else:
        form = SalaryForm(instance=salary)
    return render(request, "set_salary.html", {"form": form})



@login_required
def generate_payroll(request, user_id):
    if request.user.role not in ["admin", "hr"]:
        return redirect("payroll_list")

    salary = get_object_or_404(SalaryStructure, user_id=user_id)
    month = timezone.now().strftime("%B")
    year = timezone.now().year
    net_salary = salary.total_salary()

    PayrollRecord.objects.create(
        user=salary.user,
        month=month,
        year=year,
        net_salary=net_salary,
    )
    return redirect("payroll_list")



@login_required
def payroll_list(request):
    if request.user.role in ["admin", "hr"]:
        records = PayrollRecord.objects.all().order_by("-generated_on")
    else:
        records = PayrollRecord.objects.filter(user=request.user).order_by("-generated_on")

    return render(request, "payroll_list.html", {"records": records})
