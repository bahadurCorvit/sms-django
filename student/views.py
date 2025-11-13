from django.shortcuts import render, redirect
from .models import Student
from django.db.models import Avg

def home(request):
    total_students = Student.objects.count()
    average_age = Student.objects.aggregate(Avg('age'))['age__avg']
    
    # If you implement soft-delete, replace this with actual query
    deleted_students = 0

    context = {
        "total_students": total_students,
        "average_age": average_age,
        "deleted_students": deleted_students,
    }
    return render(request, "student/home.html", context)

def add_student(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        age = request.POST.get("age")
        address = request.POST.get("address")

        Student.objects.create(
            name=name,
            email=email,
            age=age,
            address=address
        )

        return redirect("home")

    return render(request, "student/add_student.html")

def all_students(request):
    students = Student.objects.all()
    return render(request, "student/all_students.html", {"students": students})

def edit_student(request, id):
    student = Student.objects.get(id=id)  # Get the student object by ID

    if request.method == "POST":
        student.name = request.POST.get("name")
        student.email = request.POST.get("email")
        student.age = request.POST.get("age")
        student.address = request.POST.get("address")
        student.save()  # Save changes
        return redirect("all_students")

    return render(request, "student/edit_student.html", {"student": student})

from django.shortcuts import get_object_or_404

def delete_student(request, id):
    student = get_object_or_404(Student, id=id)  # Safely get student by ID
    student.delete()  # Delete the student
    return redirect("all_students")  # Redirect to the list page

def delete_student(request, id):
    student = Student.objects.get(id=id)  # Get student by ID

    if request.method == "POST":
        student.delete()  # Delete the record
        return redirect("all_students")

    return render(request, "student/delete_student.html", {"student": student})


