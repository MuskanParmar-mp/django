from django.shortcuts import render, redirect
from .models import Student
from django.db.models import Q



# CREATE + READ + SEARCH
def student_list(request):
    search = request.GET.get('search')

    if search:
        students = Student.objects.filter(
            Q(name__icontains=search) |
            Q(email__icontains=search)
        ).order_by('name')
    else:
        students = Student.objects.all().order_by('name')

    return render(request, 'student_list.html', {'students': students})


#CREATE_DATA
def add_student(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        age = request.POST.get('age')

        Student.objects.create(name=name,email=email,age=age)
        return redirect('student_list')
    return render(request, 'add_student.html')

#DELETE DATA
def delete_student(request, id):
    student = Student.objects.get(id=id)
    student.delete()
    return redirect('student_list')

#EDIT

def edit_student(request, id):
    student = Student.objects.get(id=id)

    if request.method == "POST":
        student.name = request.POST.get('name')
        student.email = request.POST.get('email')
        student.age = request.POST.get('age')
        student.save()

        return redirect('student_list')

    return render(request, 'edit_student.html', {'student': student})    