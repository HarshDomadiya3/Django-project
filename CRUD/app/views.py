from django.shortcuts import render,redirect
from.forms import StudentForm
from .models import Student

  

def student_view(request):
    if request.method=='POST':
        a=StudentForm(request.POST)
        if a.is_valid():
            a.save()
            return redirect('show_students')
    else:
        a=StudentForm()
    return render(request, 'app/show.html', {'form': a})

def show_students(request):
    students = Student.objects.all()
    return render(request, 'app/show_students.html', {'students': students})


def update_student(request, id):
    student = Student.objects.get(id=id)  
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('show_students')
    else:
        form = StudentForm(instance=student)
    return render(request, 'app/show.html', {'form': form})  
    
    
    
def delete_student(request, id):
    student = Student.objects.get(id=id) 
    student.delete()
    return redirect('show_students')


