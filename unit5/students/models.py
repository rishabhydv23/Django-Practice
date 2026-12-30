from django.db import models

# class Student(models.Model):
#     name = models.CharField(max_length=100)
#     email = models.EmailField(unique=True)
#     age = models.IntegerField()
#     course = models.CharField(max_length=50)

#     def __str__(self):
#         return self.name


# Models using Foreign Keys,

class Department(models.Model):
    department_name = models.CharField(max_length=100)
    def __str__(self):
        return self.department_name


class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    age = models.IntegerField()
    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE
    )

    def __str__(self):
        return self.name


