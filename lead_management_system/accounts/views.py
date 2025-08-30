from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import UserRegistrationForm


def register(request):
    if request.method == "POST":
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, "Account created successfully! You are now logged in.")
            login(request, user)
            # Redirect to dashboard instead of profile
            messages.success(request,)
            return redirect('accounts:login')
           
    else:
        form = UserRegistrationForm()
    return render(request, "accounts/register.html", {"form": form})
    


@login_required(login_url="accounts:login")
def profile(request):
    return render(request, "accounts/profile.html")
