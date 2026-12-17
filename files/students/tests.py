from django.test import TestCase
from django.urls import reverse

from .models import Student


class StudentCrudTests(TestCase):
    def setUp(self):
        self.student = Student.objects.create(
            roll_number='TEST001',
            student_name='Test Student',
            age=20,
            gender='Male',
            department='CSE',
            email='test@example.com',
            phone='1234567890',
            marks='95.50',
        )

    def test_student_list_and_search(self):
        response = self.client.get(reverse('student_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Student')

        response = self.client.get(reverse('student_list'), {'q': 'TEST001'})
        self.assertContains(response, 'Test Student')

    def test_add_student(self):
        response = self.client.post(reverse('add_student'), {
            'roll_number': 'TEST002',
            'student_name': 'Another Student',
            'age': 21,
            'gender': 'Female',
            'department': 'ECE',
            'email': 'another@example.com',
            'phone': '9876543210',
            'marks': '88.25',
        })
        self.assertRedirects(response, reverse('student_list'))
        self.assertTrue(Student.objects.filter(roll_number='TEST002').exists())

    def test_edit_student(self):
        response = self.client.post(
            reverse('edit_student', args=[self.student.pk]),
            {
                'roll_number': 'TEST001',
                'student_name': 'Updated Student',
                'age': 21,
                'gender': 'Female',
                'department': 'ECE',
                'email': 'updated@example.com',
                'phone': '9876543210',
                'marks': '88.25',
            },
        )
        self.assertRedirects(response, reverse('student_list'))
        self.student.refresh_from_db()
        self.assertEqual(self.student.student_name, 'Updated Student')

    def test_delete_requires_post(self):
        url = reverse('delete_student', args=[self.student.pk])

        response = self.client.get(url)
        self.assertRedirects(response, reverse('student_list'))
        self.assertTrue(Student.objects.filter(pk=self.student.pk).exists())

        response = self.client.post(url)
        self.assertRedirects(response, reverse('student_list'))
        self.assertFalse(Student.objects.filter(pk=self.student.pk).exists())
