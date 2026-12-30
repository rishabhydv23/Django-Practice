from django.contrib import admin
from .models import Student, Department

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'name',
        'email',
        'age',
        'department'
    )

    search_fields = ('name', 'email')

    list_filter = ('department',)

admin.site.register(Department)