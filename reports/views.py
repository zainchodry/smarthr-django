from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from attendance.models import Attendance
from leave.models import LeaveRequest
from payroll.models import PayrollRecord
from django.utils import timezone

@login_required
def employee_report(request):
    user = request.user
    total_days = Attendance.objects.filter(user=user).count()
    present_days = Attendance.objects.filter(user=user, status="present").count()
    absent_days = Attendance.objects.filter(user=user, status="absent").count()
    

    leaves = LeaveRequest.objects.filter(user=user)
    approved_leaves = leaves.filter(status="approved").count()
    pending_leaves = leaves.filter(status="pending").count()

    # Payroll Summary
    payrolls = PayrollRecord.objects.filter(user=user).order_by("-generated_on")

    context = {
        "total_days": total_days,
        "present_days": present_days,
        "absent_days": absent_days,
        "approved_leaves": approved_leaves,
        "pending_leaves": pending_leaves,
        "payrolls": payrolls,
    }
    return render(request, "employee_report.html", context)

@login_required
def admin_report(request):
    if request.user.role not in ["admin", "hr"]:
        return render(request, "not_allowed.html")

    # Company-wide stats
    total_attendance = Attendance.objects.count()
    total_present = Attendance.objects.filter(status="present").count()
    total_absent = Attendance.objects.filter(status="absent").count()
    total_leaves = LeaveRequest.objects.count()
    approved_leaves = LeaveRequest.objects.filter(status="approved").count()
    total_payroll = PayrollRecord.objects.count()

    context = {
        "total_attendance": total_attendance,
        "total_present": total_present,
        "total_absent": total_absent,
        "total_leaves": total_leaves,
        "approved_leaves": approved_leaves,
        "total_payroll": total_payroll,
    }
    return render(request, "admin_report.html", context)
