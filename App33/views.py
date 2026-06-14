from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from datetime import datetime
from django.contrib import messages
from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from .forms import RegisterForm
from .models import UserProfile, Role

def register(request):
    form = RegisterForm(request.POST or None)

    if request.method == "POST":
        if form.is_valid():
            user = User.objects.create_user(
                username=form.cleaned_data["username"],
                email=form.cleaned_data["email"],
                password=form.cleaned_data["password"]
            )
            role_user, _ = Role.objects.get_or_create(name="user")
            UserProfile.objects.create(
                user=user,
                phone=form.cleaned_data["phone"],
                birth_date=form.cleaned_data["birth_date"] or None,
                role=role_user
            )
            login(request, user)
            return redirect("home")

    return render(request, "register.html", {"form": form})

def user_login(request):
    if request.method == "POST":
        user = authenticate(
            request,
            username=request.POST.get("username"),
            password=request.POST.get("password")
        )

        if user:
            login(request, user)
            return redirect("home")
        else:
            messages.error(request, "Невірний логін або пароль")

    return redirect("/")

def user_logout(request):
    logout(request)
    return redirect("/")

def home(request):
    template = loader.get_template('home.html')
    context = {
        'time': datetime.now().strftime("%H:%M:%S")
    }
    return HttpResponse(template.render(context, request))

def about(request):
    template = loader.get_template('about.html')
    context = {
        'time': datetime.now().strftime("%H:%M:%S")
    }
    return HttpResponse(template.render(context, request))

