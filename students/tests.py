from django.test import SimpleTestCase, TestCase
from django.urls import resolve, reverse

from students.models import student


class StudentListUrlTests(SimpleTestCase):
    def test_student_list_url_resolves(self):
        url = reverse("student_list")
        self.assertEqual(url, "/students/list/")
        self.assertEqual(resolve(url).url_name, "student_list")

    def test_homepage_redirects_to_student_list(self):
        response = self.client.get("/")
        self.assertRedirects(response, reverse("student_list"), fetch_redirect_response=False)


class StudentCourseFilterTests(TestCase):
    def create_student(self, student_id, name, course):
        return student.objects.create(
            student_id=student_id,
            name=name,
            age=20,
            email=f"{student_id}@example.com",
            course=course,
        )

    def test_course_filter_limits_results_and_marks_course_selected(self):
        self.create_student("STU-001", "Alex One", "BSIT")
        self.create_student("STU-002", "Jamie Two", "BSCS")

        response = self.client.get(reverse("student_list"), {"course": "BSIT"})

        self.assertContains(response, "Alex One")
        self.assertNotContains(response, "Jamie Two")
        self.assertContains(
            response,
            '<option value="BSIT" selected>BSIT</option>',
            html=True,
        )

    def test_course_filter_combines_with_search(self):
        self.create_student("STU-001", "Alex One", "BSIT")
        self.create_student("STU-002", "Jamie Two", "BSIT")

        response = self.client.get(
            reverse("student_list"),
            {"course": "BSIT", "q": "Alex"},
        )

        self.assertContains(response, "Alex One")
        self.assertNotContains(response, "Jamie Two")

    def test_pagination_keeps_course_filter(self):
        for number in range(11):
            self.create_student(
                f"STU-{number:03}",
                f"Student {number}",
                "BSIT",
            )

        response = self.client.get(reverse("student_list"), {"course": "BSIT"})

        self.assertContains(response, "course=BSIT&amp;page=2")
