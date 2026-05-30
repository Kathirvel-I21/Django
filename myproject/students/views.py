from django.shortcuts import render, redirect, get_object_or_404
from .models import Student

def Student_list(request):
    students = Student.objects.all()
    return render(request, 'students/list.html', {'students': students})

#Add Students
def student_add(request):
    if request.method == 'POST':
        name = request.POST['name']
        email = request.POST['email']
        age = request.POST['age']
        course = request.POST['course']
        Student.objects.create(name=name, email=email, age=age, course=course)
        return redirect('student_list')
    return render(request, 'students/add.html')

# Edit Students 
def student_edit(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        student.name = request.POST['name']
        student.email = request.POST['email']
        student.age = request.POST['age']
        student.course = request.POST['course']
        student.save()
        return redirect('student_list')
    return render(request, 'students/edit.html', {'student': student})

# Delete Student
def student_delete(request,pk):
    student = get_object_or_404(Student, pk=pk)
    student.delete()
    return redirect('student_list')

# Create your views here.
