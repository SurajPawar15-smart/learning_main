from django.shortcuts import render, redirect,get_object_or_404
from .models import Student

# Create your views here.
# READ
def student_list(request):
    students = Student.objects.all()
    return render(request, 'students/student_list.html', {'students': students})

# CREATE
def student_create(request):
    if request.method == "POST":
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        age = request.POST.get('age')
        grade = request.POST.get('grade')

        Student.objects.create(
            first_name=first_name,
            last_name=last_name,
            age=age,
            grade=grade
        )
        return redirect('student_list')

    return render(request, 'students/student_form.html')

# UPDATE
def student_update(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        student.first_name = request.POST.get('first_name')
        student.last_name = request.POST.get('last_name')
        student.age = request.POST.get('age')
        student.grade = request.POST.get('grade')
        student.save()
        return redirect('student_list')

    return render(request, 'students/student_form.html', {'student': student})

# DELETE    
# def student_delete(request, id):
#     student = Student.objects.get(id=id)
#     student.delete()
#     return redirect('student_list')

def student_delete(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        student.delete()
        return redirect('student_list')

    return render(request, 'students/student_confirm_delete.html', {'student': student})