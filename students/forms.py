from django import forms
from .models import Teacher, student


class StudentForm(forms.ModelForm):
    class Meta:
        model = student
        fields = [
            "student_id",
            "name",
            "age",
            "email",
            "course",
            "year_level",
        ]

        widgets = {
            "year_level": forms.NumberInput(attrs={"min": 1, "max": 4}),
        }

    def clean_year_level(self):
        year_level = self.cleaned_data.get("year_level")
        if year_level is not None and not 1 <= year_level <= 4:
            raise forms.ValidationError("Year level must be between 1 and 4.")
        return year_level


class TeacherForm(forms.ModelForm):
    class Meta:
        model = Teacher
        fields = ["teacher_id", "name", "email", "department", "subject"]