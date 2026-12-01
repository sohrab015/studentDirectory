from django.http import HttpResponse

def student_list(request):
    return HttpResponse("Wellcome to Student Directory")

def student_detail(request, pk):
    return HttpResponse(f"Student ID: {pk}")