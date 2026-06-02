from django.shortcuts import render,render,redirect,get_object_or_404
from .models import employee
from django.contrib import messages
from .form import employeeForm

# Create your views here.
def home(request):
    return render(request,'')

def showData(request):
    emps = employee.objects.all()

    if request.method=="POST":

         form = employeeForm(request.POST)
         if form.is_valid():
             form.save()
             messages.success(request,"Save data Sucessful")
             return redirect('home')
    else:
        form = employeeForm()
    return render(request,'table/index.html',{"emps":emps,"form":form})

def editData(request,id):
    emp = get_object_or_404(employee,id=id)

    if request.method=="POST":
         form = employeeForm(request.POST,instance=emp)
         if form.is_valid():
             form.save()
             messages.success(request,"Update Data Sucessful")
             return redirect('home')
    else:
        form = employeeForm(instance=emp)
    return render(request,'table/editeemp.html',{"id":id,"form":form})

def deletEmp(request,id):
    emp =get_object_or_404(employee,id=id)
    emp.delete()
    messages.success(request,"Delete Data Sucessful")
    return redirect("home")