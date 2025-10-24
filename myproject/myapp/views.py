from django.shortcuts import render,redirect

from .models import *

def homepage(request):
    return render(request,"home.html")

def Register(request):
    return render(request,"studetails.html")

def addstudent(request):
    if request.method=='POST':
        na=request.POST.get('sname')
        em=request.POST.get('semail')
        mob=request.POST.get('snumber')
        psw=request.POST.get('spassword')
        student_details.objects.create(Name=na,Email=em,Mobile=mob,Password=psw)
        
    return render(request,"studetails.html")

def getstudent(request):
    student_data=student_details.objects.all()
    return render(request,"tables.html",{"data":student_data})

def delete_user(request,userid):
    u=student_details.objects.get(id=userid)
    u.delete()
    return redirect('getdata')

def edit_user(request,userid):
    u=student_details.objects.filter(id=userid).values()
    if request.method=='POST':
        na=request.POST.get('sname')
        em=request.POST.get('semail')
        mob=request.POST.get('snumber')
        psw=request.POST.get('spassword')
        u.update(Name=na,Email=em,Mobile=mob,Password=psw)
        return redirect('getdata')
    return render(request,"edit.html",{"data":u[0]})
        