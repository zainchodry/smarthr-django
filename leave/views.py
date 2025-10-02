from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import LeaveRequest
from .forms import LeaveRequestForm
from django.contrib import messages




@login_required
def apply_leave(request):
    if request.method == "POST":
        form = LeaveRequestForm(request.POST)
        if form.is_valid():
            leave = form.save(commit=False)
            leave.user = request.user
            leave.save()
            return redirect("leave_list")
    else:
        form = LeaveRequestForm()
    return render(request, "apply_leave.html", {"form": form})



@login_required
def leave_list(request):
    if request.user.role in ["admin", "hr"]:
        leaves = LeaveRequest.objects.all().order_by("-applied_on")
    else:
        leaves = LeaveRequest.objects.filter(user=request.user).order_by("-applied_on")
    return render(request, "leave_list.html", {"leaves": leaves})

@login_required
def approve_leave(request, pk):
    if request.user.role not in ["admin", "hr"]:
        return redirect("leave_list")
    leave = get_object_or_404(LeaveRequest, pk=pk)
    leave.status = "Approved"  # Capitalized
    leave.save()
    messages.success(request, "Leave approved successfully ✅")
    return redirect("leave_list")


@login_required
def reject_leave(request, pk):
    if request.user.role not in ["admin", "hr"]:
        return redirect("leave_list")
    leave = get_object_or_404(LeaveRequest, pk=pk)
    leave.status = "Rejected"  # Capitalized
    leave.save()
    messages.warning(request, "Leave rejected ❌")
    return redirect("leave_list")
