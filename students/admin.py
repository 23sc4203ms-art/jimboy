from django.contrib import admin

# Register your models here.
from .models import Teacher, student

admin.site.register([student, Teacher])