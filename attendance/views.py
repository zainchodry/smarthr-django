from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Attendance
from .forms import *
from django.utils import timezone

@login_required
def mark_attendance(request):
    today = timezone.now().date()
    attendance, created = Attendance.objects.get_or_create(user=request.user, date=today)

    if request.method == "POST":
        form = AttendanceForm(request.POST, instance=attendance)
        if form.is_valid():
            form.save()
            return redirect("attendance_list")
    else:
        form = AttendanceForm(instance=attendance)

    return render(request, "mark_attendance.html", {"form": form, "attendance": attendance})

@login_required
def attendance_list(request):
    if request.user.role in ["admin", "hr"]:
        records = Attendance.objects.all().order_by("-date")
    else:
        records = Attendance.objects.filter(user=request.user).order_by("-date")

    return render(request, "attendance_list.html", {"records": records})



