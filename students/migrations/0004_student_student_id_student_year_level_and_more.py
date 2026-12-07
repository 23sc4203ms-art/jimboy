from django.db import migrations, models


def populate_student_ids(apps, schema_editor):
    Student = apps.get_model('students', 'Student')
    for i, student in enumerate(Student.objects.all().order_by('id'), start=1):
        student.student_id = f'22-SN-{i:04d}'
        student.save(update_fields=['student_id'])


class Migration(migrations.Migration):

    dependencies = [
        ('students', '0003_student_address'),
    ]

    operations = [
        
        migrations.AddField(
            model_name='student',
            name='student_id',
            field=models.CharField(default='22-SN-0000', max_length=20),
        ),
        
        migrations.RunPython(populate_student_ids, migrations.RunPython.noop),
       
        migrations.AlterField(
            model_name='student',
            name='student_id',
            field=models.CharField(default='22-SN-0000', max_length=20, unique=True),
        ),
        
        migrations.AddField(
            model_name='student',
            name='year_level',
            field=models.IntegerField(default=1),
        ),
    ]