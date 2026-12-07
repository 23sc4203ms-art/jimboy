from django.db import models

# Create your models here.
class student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    course = models.CharField(max_length=200)
    email = models.CharField(max_length=200, unique=True)
    address = models.CharField(max_length=255, blank=True, default="")
    year_level = models.IntegerField(default=1)
    student_id = models.CharField( default="22-SN-0000", max_length=20, unique=True                
    )
    def __str__(self):
        return f" {self.student_id} - {self.name}"


class Teacher(models.Model):
    teacher_id = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    department = models.CharField(max_length=100)
    subject = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.teacher_id} - {self.name}"
     