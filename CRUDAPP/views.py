from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Student
from .forms import StudentForm

def student_list(request):
    students = Student.objects.all().order_by("roll_number")
    return render(request, "app/student_list.html", {"students": students})

def student_create(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Student record added successfully.")
            return redirect("student_list")
    else:
        form = StudentForm()
    return render(request, "app/student_form.html", {
        "form": form,
        "page_title": "Add Student",
        "button_text": "Save Student",
    })

def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, "Student record updated successfully.")
            return redirect("student_list")
    else:
        form = StudentForm(instance=student)
    return render(request, "app/student_form.html", {
        "form": form,
        "page_title": "Update Student",
        "button_text": "Update Student",
    })

def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        student.delete()
        messages.success(request, "Student record deleted successfully.")
        return redirect("student_list")
    return render(request, "app/student_confirm_delete.html", {"student": student})
