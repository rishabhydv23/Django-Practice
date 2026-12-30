from django import forms

class StudentForm(forms.Form):

    name = forms.CharField(
        max_length=100,
        label="Student Name"
    )

    email = forms.EmailField(
        label="Email Address"
    )

    course = forms.CharField(
        max_length=50,
        label="Course"
    )