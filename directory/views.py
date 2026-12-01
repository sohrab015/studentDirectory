from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from .models import Student, Course
from django.shortcuts import redirect
from .forms import StudentForm, CourseForm
from django.views.decorators.http import require_POST
from django.contrib import messages


from django.core.paginator import Paginator

def student_list(request):
    query = request.GET.get("q", "")

    students = Student.objects.prefetch_related(
        "courses"
    ).order_by("name")

    if query:
        students = students.filter(name__icontains=query)

    paginator = Paginator(students, 5)

    page_number = request.GET.get("page")

    page_obj = paginator.get_page(page_number)

    courses = Course.objects.all().order_by("title")

    return render(
        request,
        "directory/student_list.html",
        {
            "students": page_obj,
            "courses": courses,
            "query": query,
        }
    )


def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)

    return render(
        request,
        "directory/student_detail.html",
        {"student": student}
    )
    
def student_create(request):

    if request.method == "POST":
        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("directory:student_list")

    else:
        form = StudentForm()

    return render(
        request,
        "directory/student_form.html",
        {"form": form}
    )
    
def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)

    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)

        if form.is_valid():
            form.save()
            return redirect("directory:student_detail", pk=student.pk)

    else:
        form = StudentForm(instance=student)

    return render(
        request,
        "directory/student_form.html",
        {"form": form}
    )
    
@require_POST
def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)

    if request.method == "POST":
        student.delete()
        messages.success(request, "Student deleted successfully.")
        return redirect("directory:student_list")

    return render(
        request,
        "directory/student_confirm_delete.html",
        {"student": student}
    )
    
def course_create(request):
    if request.method == "POST":
        form = CourseForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("directory:student_list")

    else:
        form = CourseForm()

    return render(
        request,
        "directory/course_form.html",
        {"form": form}
    )
    
def course_update(request, pk):
    course = get_object_or_404(Course, pk=pk)

    if request.method == "POST":
        form = CourseForm(request.POST, instance=course)

        if form.is_valid():
            form.save()
            return redirect("directory:student_list")

    else:
        form = CourseForm(instance=course)

    return render(
        request,
        "directory/course_form.html",
        {"form": form}
    )