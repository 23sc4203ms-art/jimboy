from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.core.paginator import Paginator
from django.db.models import Q

from students.forms import StudentForm, TeacherForm
from students.models import Teacher, student

# Create your views here.
def student_create(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("student_list")
    else:
        form = StudentForm()

    return render(request, "students/student_form.html", {"form": form})


def student_update(request, pk):
    selected_student = get_object_or_404(student, pk=pk)
    if request.method == "POST":
        form = StudentForm(request.POST, instance=selected_student)
        if form.is_valid():
            form.save()
            return redirect("student_list")
    else:
        form = StudentForm(instance=selected_student)

    return render(
        request,
        "students/student_form.html",
        {"form": form, "student": selected_student},
    )


def student_delete(request, pk):
    selected_student = get_object_or_404(student, pk=pk)
    if request.method == "POST":
        selected_student.delete()
        return redirect("student_list")

    return render(
        request,
        "students/student_confirm_delete.html",
        {"student": selected_student},
    )


def home(request):
    return HttpResponse("Welcome to the Home Page!")

def about(request):
    return HttpResponse("This is the About Page.")

def student_list(request):
    search_query = request.GET.get("q", "").strip()
    course_filter = request.GET.get("course", "")
    courses = student.objects.order_by("course").values_list(
        "course", flat=True
    ).distinct()
    students = student.objects.order_by("pk")
    if course_filter:
        students = students.filter(course=course_filter)

    if search_query:
        student_search = (
            Q(student_id__icontains=search_query)
            | Q(name__icontains=search_query)
            | Q(email__icontains=search_query)
            | Q(course__icontains=search_query)
        )
        if search_query.isdecimal():
            student_search |= Q(age=int(search_query)) | Q(year_level=int(search_query))
        students = students.filter(student_search)

    page_obj = Paginator(students, 10).get_page(
        request.GET.get("page")
    )
    return render(
        request,
        "students/student_list.html",
        {
            "students": page_obj,
            "page_obj": page_obj,
            "search_query": search_query,
            "course_filter": course_filter,
            "courses": courses,
        },
    )


def teacher_list(request):
    search_query = request.GET.get("q", "").strip()
    teachers = Teacher.objects.order_by("teacher_id")
    if search_query:
        teachers = teachers.filter(
            Q(teacher_id__icontains=search_query)
            | Q(name__icontains=search_query)
            | Q(email__icontains=search_query)
            | Q(department__icontains=search_query)
            | Q(subject__icontains=search_query)
        )

    page_obj = Paginator(teachers, 10).get_page(
        request.GET.get("page")
    )
    return render(
        request,
        "students/teacher_list.html",
        {
            "teachers": page_obj,
            "page_obj": page_obj,
            "search_query": search_query,
        },
    )


def teacher_create(request):
    if request.method == "POST":
        form = TeacherForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("teacher_list")
    else:
        form = TeacherForm()

    return render(request, "students/teacher_form.html", {"form": form})


def teacher_update(request, pk):
    selected_teacher = get_object_or_404(Teacher, pk=pk)
    if request.method == "POST":
        form = TeacherForm(request.POST, instance=selected_teacher)
        if form.is_valid():
            form.save()
            return redirect("teacher_list")
    else:
        form = TeacherForm(instance=selected_teacher)

    return render(
        request,
        "students/teacher_form.html",
        {"form": form, "teacher": selected_teacher},
    )


def teacher_delete(request, pk):
    selected_teacher = get_object_or_404(Teacher, pk=pk)
    if request.method == "POST":
        selected_teacher.delete()
        return redirect("teacher_list")

    return render(
        request,
        "students/teacher_confirm_delete.html",
        {"teacher": selected_teacher},
    )
