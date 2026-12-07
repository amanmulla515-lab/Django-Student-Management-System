

# Create your views here.


from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from .forms import StudentForm


# 1. Display Student List
def student_list(request):

    students = Student.objects.all().order_by('id')

    search = request.GET.get('search')

    if search:
        students = students.filter(
            name__icontains=search
        ) | students.filter(
            roll_number__icontains=search
        )

    return render(
        request,
        'myapp/student_list.html',
        {'students': students}
    )


# 2. Add Student
def add_student(request):

    if request.method == 'POST':

        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('student_list')

    else:
        form = StudentForm()

    return render(
        request,
        'myapp/student_form.html',
        {'form': form, 'title': 'Add Student'}
    )


# 3. View Student Details
def student_detail(request, id):

    student = get_object_or_404(Student, id=id)

    return render(
        request,
        'myapp/student_detail.html',
        {'student': student}
    )


# 4. Update Student
def update_student(request, id):

    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':

        form = StudentForm(request.POST, instance=student)

        if form.is_valid():
            form.save()
            return redirect('student_list')

    else:
        form = StudentForm(instance=student)

    return render(
        request,
        'myapp/student_form.html',
        {'form': form, 'title': 'Update Student'}
    )


# 5. Delete Student
def delete_student(request, id):

    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        student.delete()
        return redirect('student_list')

    return render(
        request,
        'myapp/student_confirm_delete.html',
        {'student': student}
    )

