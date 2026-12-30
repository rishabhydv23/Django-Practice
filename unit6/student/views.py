from django.shortcuts import render
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required


def set_cookie(request):
    response = HttpResponse("Cookies created successfully")

    response.set_cookie('username', 'rishabh', max_age=3600)
    return response


def get_cookie(request):
    username = request.COOKIES.get('username')

    if username:
        return HttpResponse(f"Welcome {username}")

    return HttpResponse("Cookies not found")


def delete_cookie(request):
    response = HttpResponse("Cookies deleted")
    response.delete_cookie('username')
    return response


def create_session(request):
    request.session['name'] = 'Rishabh'
    request.session['age'] = 21
    request.session['email'] = 'rishu@gmail'
    return HttpResponse("Session created successfully")


def get_session(request):
    name = request.session.get('name')
    age = request.session.get('age')
    return HttpResponse(
        f"Name: {name}, Age: {age}"
    )

def update_session(request):
    request.session['name'] = 'Rahul'
    return HttpResponse("Session Updated")

def delete_session(request):
    request.session.pop('name', None)
    return HttpResponse("Name Removed From Session")


def clear_session(request):
    request.session.flush()
    return HttpResponse("Session Cleared")


from django.contrib.auth.models import User
def users(request):
    users = User.objects.all()
    result = ""
    for user in users:
        result += user.username + "<br>"

    return HttpResponse (result)


def search_user(request):
    user = User.objects.get(username='rishabh')
    return HttpResponse(
        f"Username: {user.username}, Email: {user.email}"
    )

# def search_user(request):
#     user = User.objects.filter(
#         username='rishabh'
#     ).first()
#     if user:
#         return HttpResponse(user.email)
#     return HttpResponse("User Not Found")




#  Login and Logout URLs in Django
from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth import authenticate, login

def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request,username=username,password=password)

        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            return HttpResponse("Invalid Username or Password")
    return render(request, 'login.html')




@login_required(login_url='login')
def dashboard(request):
    return HttpResponse("Welcome to Student Dashboard")



# login logout
from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout


def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        # Check username already exists
        if User.objects.filter(username=username).exists():
            return HttpResponse("Username already exists")

        # Create new user
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        return redirect('login')

    return render(request, 'register.html')


def user_logout(request):
    logout(request)
    return redirect('login')