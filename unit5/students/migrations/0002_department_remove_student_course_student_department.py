from django.db import migrations, models
import django.db.models.deletion


def create_default_department(apps, schema_editor):
    Department = apps.get_model('students', 'Department')
    Student = apps.get_model('students', 'Student')

    department, _ = Department.objects.get_or_create(department_name='General')
    Student.objects.filter(department__isnull=True).update(department=department)


class Migration(migrations.Migration):

    dependencies = [
        ('students', '0001_initial'),
    ]

    operations = [
        migrations.CreateModel(
            name='Department',
            fields=[
                ('id', models.BigAutoField(
                    auto_created=True,
                    primary_key=True,
                    serialize=False,
                    verbose_name='ID',
                )),
                ('department_name', models.CharField(max_length=100)),
            ],
        ),
        migrations.AddField(
            model_name='student',
            name='department',
            field=models.ForeignKey(
                null=True,
                on_delete=django.db.models.deletion.CASCADE,
                to='students.department',
            ),
        ),
        migrations.RunPython(create_default_department, migrations.RunPython.noop),
        migrations.AlterField(
            model_name='student',
            name='department',
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.CASCADE,
                to='students.department',
            ),
        ),
        migrations.RemoveField(
            model_name='student',
            name='course',
        ),
    ]
