from django.shortcuts import render,redirect,get_object_or_404
from .models import Student
from .forms import StudentForm
#list Students
def student_list(request):
    student = Student.objects.all()
    return render(request,'student_list.html',{'student':student})
def student_create(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request, 'student_form.html', {'form':form})
def student_update(request,pk):
    student = get_object_or_404(Student,pk=pk)
    if request.method == "POST":
        form = StudentForm(request.POST,instance=student)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm(instance=student)
    return render(request, 'student_form.html', {'form':form})

def student_delete(request,pk):
    student = get_object_or_404(Student,pk=pk)
    if request.method == "POST":
        student.delete()
        return redirect('student_list')
    return render(request, 'student_confirm_delete.html', {'student':student})


    
