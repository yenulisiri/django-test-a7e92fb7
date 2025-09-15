from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Todo

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_todo_creation(self):
        """Test creating a Todo instance."""
        todo = Todo.objects.create(title="Test Todo", completion_status=True)
        self.assertEqual(todo.title, "Test Todo")
        self.assertEqual(todo.completion_status, True)
        self.assertEqual(str(todo), "Test Todo")  # Test __str__ method

    def test_todo_default_completion_status(self):
        """Test default value of completion_status is False."""
        todo = Todo.objects.create(title="Test Todo")
        self.assertFalse(todo.completion_status)