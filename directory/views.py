
from django.shortcuts import render
from django.http import HttpResponse


def student_list(request):

    students = [
        {
            "pk": 1,
            "name": "Sohrab",
            "email": "sohrab@gmail.com"
        },
        {
            "pk": 2,
            "name": "Rakib",
            "email": "rahim@gmail.com"
        },
        {
            "pk": 3,
            "name": "Risat",
            "email": "risaat@gmail.com"
        },
    ]

    return render(
        request,
        "directory/student_list.html",
        {"students": students}
    )


def student_detail(request, pk):
    return HttpResponse(f"Student ID: {pk}")
