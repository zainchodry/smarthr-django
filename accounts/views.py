from django.shortcuts import render, redirect
from . models import *
from . forms import *
from django.contrib import messages
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required






def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Account created successfully! You can now login.")
            return redirect("login")
        else:
            messages.error(request, "Registration failed. Please correct the errors below.")
            return render(request, "register.html", {"form": form})
    
    form = RegisterForm()
    return render(request, "register.html", {"form": form})


@login_required
def dashboard(request):
    return render(request, "dashboard.html", {"user": request.user})


def logout_view(request):
    logout(request)
    return redirect("login")



