from django.shortcuts import render
from .models import *
# Create your views here.
def Register_page(request):
    return render(request,"app/register.html")
# view for user register

def User_register(request):
    if request.method=="POST":
        fname=request.POST.get("fname")
        lname=request.POST.get("lname")
        email=request.POST.get("email")
        contact=request.POST.get("contact")
        password=request.POST.get("password")
        cpassword=request.POST.get("cpassword")
        # check user exist or not
        user=User.objects.filter(Email=email)
        if user:
            message="User already exist"
            return render(request,"app/register.html",{"msg":message})
        else:
            if password==cpassword:
               newuser=User.objects.create(Firstname=fname,Lastname=lname,Email=email,Contact=contact,Password=password)
               message="User register successfully"
               return render(request,"app/login.html",{"msg":message})
            else:
                message="Password and Confirm Password are not match"
                return render(request,"app/register.html",{"msg":message})
def Login_page(request):
    return render(request,"app/login.html")
def Login_user(request):
    if request.method=="POST":
        email=request.POST["email"]
        password=request.POST["password"]
        # check user exist or not
        user=User.objects.get(Email=email)
        if user:
            if user.Password==password:
                request.session['Firstname']=user.Firstname
                request.session['Lastname']=user.Lastname
                request.session['Email']=user.Email
            message="Login successfully"
            return render(request,"app/home.html",{"msg":message})
        else:
            message="Invalid email and password"
            return render(request,"app/login.html",{"msg":message})
    else:
        message="User does not exist"
        return render(request,"app/login.html",{"msg":message})