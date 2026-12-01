from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from .models import Student


def student_list(request):
    students = Student.objects.all().order_by("name")

    return render(
        request,
        "directory/student_list.html",
        {"students": students}
    )


def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)

    return render(
        request,
        "directory/student_detail.html",
        {"student": student}
    )