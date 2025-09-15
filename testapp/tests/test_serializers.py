from django.test import TestCase
from rest_framework.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Todo
from testapp.serializers import TodoSerializer

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_todo_serializer_valid_data(self):
        """Test serializer with valid data."""
        data = {'title': 'Test Todo', 'completion_status': True}
        serializer = TodoSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        todo = serializer.save()
        self.assertEqual(todo.title, 'Test Todo')
        self.assertTrue(todo.completion_status)

    def test_todo_serializer_invalid_data(self):
        """Test serializer with invalid data."""
        data = {'title': 123, 'completion_status': 'abc'}  # Invalid types
        serializer = TodoSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('title', serializer.errors)
        self.assertIn('completion_status', serializer.errors)

    def test_todo_serializer_update(self):
        """Test serializer update functionality."""
        todo = Todo.objects.create(title='Original Title', completion_status=False)
        data = {'title': 'Updated Title', 'completion_status': True}
        serializer = TodoSerializer(todo, data=data)
        self.assertTrue(serializer.is_valid())
        serializer.save()
        todo.refresh_from_db()
        self.assertEqual(todo.title, 'Updated Title')
        self.assertTrue(todo.completion_status)