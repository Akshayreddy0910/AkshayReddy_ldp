import json
from django.test import TestCase
from django.urls import reverse
from .models import Department, Course, Student, StudentProfile
from .serialization_utils import serialize_data, deserialize_data

class PollsTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.department = Department.objects.create(
            name="Test Department"
        )
        cls.course = Course.objects.create(
            name="Test Course",
            department=cls.department
        )
        cls.student = Student.objects.create(
            full_name="Test Student",
            email="test@example.com",
            age=21
        )
        cls.profile = StudentProfile.objects.create(
            student=cls.student
        )
        cls.student.courses.add(cls.course)

    # Model and relationship tests
    def test_model_relationships(self):
        self.assertEqual(self.course.department, self.department)
        self.assertEqual(self.student.profile, self.profile)
        self.assertIn(self.course, self.student.courses.all())

    # CRUD tests
    def test_create_student(self):
        student = Student.objects.create(
            full_name="New Student",
            email="new@example.com",
            age=22
        )
        self.assertTrue(
            Student.objects.filter(pk=student.pk).exists()
        )
        
    def test_read_student(self):
        student = Student.objects.get(pk=self.student.pk)
        self.assertEqual(student.full_name, "Test Student")

    def test_update_student(self):
        self.student.full_name = "Updated Student"
        self.student.save()
        self.student.refresh_from_db()
        self.assertEqual(self.student.full_name, "Updated Student")

    def test_delete_student(self):
        student_id = self.student.pk
        self.student.delete()
        self.assertFalse(
            Student.objects.filter(pk=student_id).exists()
        )

    # View tests
    def test_home_page(self):
        response = self.client.get(reverse("polls:home"))
        self.assertEqual(response.status_code, 200)

    def test_invalid_question(self):
        response = self.client.get(
            reverse(
                "polls:question_detail",
                kwargs={"question_id": 999}
            )
        )
        self.assertEqual(response.status_code, 404)

    # Serialization tests
    def test_json_serialization(self):
        data = serialize_data(
            Student.objects.filter(pk=self.student.pk)
        )
        self.assertEqual(json.loads(data)[0]["pk"], self.student.pk)

    def test_xml_serialization(self):
        data = serialize_data(
            Student.objects.filter(pk=self.student.pk),
            output_format="xml"
        )

        self.assertIn(self.student.full_name, data)

    # Deserialization tests
    def test_json_deserialization(self):
        data = serialize_data(
            Student.objects.filter(pk=self.student.pk)
        )

        result = list(deserialize_data(data))

        self.assertEqual(
            result[0].object.full_name,
            self.student.full_name
        )

    def test_xml_deserialization(self):
        data = serialize_data(
            Student.objects.filter(pk=self.student.pk),
            output_format="xml"
        )

        result = list(
            deserialize_data(data, input_format="xml")
        )

        self.assertEqual(
            result[0].object.full_name,
            self.student.full_name
        )