from django import forms

class StudentForm(forms.Form):

    name = forms.CharField(
        max_length=50,
        label="Student Name"
    )

    email = forms.EmailField(
        label="Email"
    )

    age = forms.IntegerField(
        min_value=18,
        max_value=30,
        label="Age"
    )

    course = forms.ChoiceField(
        choices=[
            ('BTECH', 'B.Tech'),
            ('BCA', 'BCA'),
            ('MCA', 'MCA'),
        ],
        label="Course"
    )