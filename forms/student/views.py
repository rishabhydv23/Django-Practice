from django.shortcuts import render
from .forms import StudentForm

def register(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            age = form.cleaned_data['age']
            course = form.cleaned_data['course']
            return render(request, 'success.html', {
                'name': name,
                'email': email,
                'age': age,
                'course': course
            })

    else:
        form = StudentForm()

    return render(request, 'register.html', {
        'form': form
    })