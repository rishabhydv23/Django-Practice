from django.shortcuts import render, redirect
from django.http import HttpResponse


def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')


# Create your views here.
# def home(request):
#     return HttpResponse("welcome to the home page");

def student_list(request):
    students = [
        {"id": 1, "name": "Rishabh", "course": "B.Tech"},
        {"id": 2, "name": "Rahul", "course": "BCA"},
        {"id": 3, "name": "Aman", "course": "B.Tech"}
    ]
    result = ""
    for student in students:
        result += f"""
        ID: {student['id']} <br>
        Name: {student['name']} <br>
        Course: {student['course']} <br><br>
        <hr>
        """
    return HttpResponse(result)



def student_details(request, id):
    students ={
        1:"rishabh",
        2:"dileep",
        3:"rahul",
    };

    if id in students:
        name = students[id];
        return HttpResponse( f"Student id is {id} and name is {name}");

    return HttpResponse("Student not found");



def student_profile(request, id, name):
    return HttpResponse( f"Student id is {id} and name is {name}");



def student_by_id(request,id):
    return HttpResponse(f"Student Id: {id}")


def search_student(request):
    if request.method == 'GET':
        name = request.GET.get('name')
        if name:
            return HttpResponse(
                f"Searching Student: {name}"
            )
    return render(request, 'student/get_form.html')


# def register(request):
#     if request.method =='POST':
#         name = request.POST.get('name')
#         email = request.POST.get('email')

#         return HttpResponse(f" Student name is {name} <br> and email is {email}")

#     return render(request, 'student/post_form.html')



def registration_success(request):
    return HttpResponse("Student registered successfully")


def register(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')

        return redirect('registration_success')

    return render(request, 'student/post_form.html')



# from .forms import StudentForm
# def register(request):
#     if request.method == 'POST':
#         form = StudentForm(request.POST)
#         if form.is_valid():
#             name = form.cleaned_data['name']
#             email = form.cleaned_data['email']
#             course = form.cleaned_data['course']
#             print(name, email, course)
#             return redirect('registration_success')

#     else:
#         form = StudentForm()

#     return render(request,'student/register.html',{'form': form})




# def contact(request):
    