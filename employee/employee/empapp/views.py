from django.shortcuts import render,redirect,get_object_or_404
from .models import Employee
from .forms import EmployeeForm

# Create your views here.
#list Students
def home(request):
    employee = Employee.objects.all()
    return render(request,'home.html',{'employee':employee})
def employee_create(request):
    if request.method == "POST":
        form = EmployeeForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect('home')
        else:
            print(form.errors)
    else:
        form = EmployeeForm()
    return render(request, 'employee_form.html', {'form':form})
def employee_update(request,pk):
    employee = get_object_or_404(Employee,pk=pk)
    if request.method == "POST":
        form = EmployeeForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect('home')
        else:
            print(form.errors)
    else:
        form = EmployeeForm(instance=employee)
    return render(request, 'employee_form.html', {'form':form})

def employee_delete(request,pk):
    employee = get_object_or_404(Employee,pk=pk)
    if request.method == "POST":
        employee.delete()
        return redirect('home')
    return render(request, 'employee_delete.html', {'employee':employee})


    
