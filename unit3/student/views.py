from django.shortcuts import render

def home(request):
    return render(request, 'student.html')


def home(request):
    name = "Rishabh"
    return render(
        request,
        'student.html',
        {'name': name}
    )

def home(request):
    data = {
        'name': 'Rishabh',
        'age': 21,
        'course': 'B.Tech CSE'
    }
    return render(request, 'student.html', data)


def about(request):
    return render(request, 'about.html')


