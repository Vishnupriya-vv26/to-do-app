import http

from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login
from django.contrib import messages
from django.shortcuts import render, redirect
from .models import Todo
from django.http import HttpResponse


def signup(request):
    if request.method == "POST":
        name = request.POST.get("name")
        phone= request.POST.get("phone")
        email= request.POST.get("email")
        password= request.POST.get("password")
        obj= User.objects.create_user(username=name,password=password,email=email)
        obj.save()
        return redirect('signin')
    return render(request, "signup.html")
def signin(request):
    if request.method == "POST":
        name = request.POST.get("name")
        password = request.POST.get("password")

        user = authenticate(username=name, password=password)

        if user is not None:
            login(request, user)
            return redirect("signup")   # change if needed
        else:
            messages.error(request, "Username or Password is incorrect")
        return redirect("todo")
    return render(request, "signin.html")


def create(request):
    if request.method == "POST":
      name=request.POST.get("title")
      date=request.POST.get("date")
      Todo.objects.create(title=name,date=date)
    tasks=Todo.objects.all()
    return render(request , "todo.html",{'tasks':tasks})
def delete(request, id):
    task=Todo.objects.get(id=id)
    task.delete()
    return redirect('todo')