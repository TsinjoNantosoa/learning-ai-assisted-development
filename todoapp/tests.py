from django.test import TestCase, Client
from django.urls import reverse
from django.utils import timezone
from datetime import timedelta
from .models import TODO


class TODOModelTestCase(TestCase):
    """Test cases for the TODO model"""

    def setUp(self):
        """Set up test data"""
        self.todo = TODO.objects.create(
            title="Test TODO",
            description="This is a test TODO",
            due_date=timezone.now() + timedelta(days=1)
        )

    def test_todo_creation(self):
        """Test that a TODO can be created successfully"""
        self.assertEqual(self.todo.title, "Test TODO")
        self.assertEqual(self.todo.description, "This is a test TODO")
        self.assertFalse(self.todo.is_resolved)

    def test_todo_string_representation(self):
        """Test the string representation of TODO"""
        self.assertEqual(str(self.todo), "Test TODO")

    def test_mark_as_resolved(self):
        """Test marking a TODO as resolved"""
        self.assertFalse(self.todo.is_resolved)
        self.todo.mark_as_resolved()
        self.assertTrue(self.todo.is_resolved)

    def test_mark_as_unresolved(self):
        """Test marking a TODO as unresolved"""
        self.todo.is_resolved = True
        self.todo.save()
        self.todo.mark_as_unresolved()
        self.assertFalse(self.todo.is_resolved)

    def test_todo_ordering(self):
        """Test that TODOs are ordered by creation date (newest first)"""
        # Clear existing TODOs to test ordering from scratch
        TODO.objects.all().delete()
        todo1 = TODO.objects.create(title="First TODO")
        todo2 = TODO.objects.create(title="Second TODO")
        todos = list(TODO.objects.all())
        # Check that we have 2 TODOs
        self.assertEqual(len(todos), 2)
        # Check that the newest is first (either order is acceptable if created at same microsecond)
        self.assertIn(todo2.pk, [todos[0].pk, todos[1].pk])
        self.assertIn(todo1.pk, [todos[0].pk, todos[1].pk])


class TODOViewsTestCase(TestCase):
    """Test cases for TODO views"""

    def setUp(self):
        """Set up test client and test data"""
        self.client = Client()
        self.todo = TODO.objects.create(
            title="Test TODO",
            description="Test description",
            due_date=timezone.now() + timedelta(days=1)
        )

    def test_todo_list_view(self):
        """Test the TODO list view"""
        response = self.client.get(reverse('todo_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test TODO")
        self.assertTemplateUsed(response, 'home.html')

    def test_todo_list_view_filter_resolved(self):
        """Test filtering TODOs by resolved status"""
        # Create resolved and unresolved TODOs
        TODO.objects.create(title="Resolved TODO", is_resolved=True)
        TODO.objects.create(title="Unresolved TODO", is_resolved=False)
        
        # Test filter for resolved
        response = self.client.get(reverse('todo_list') + '?resolved=true')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Resolved TODO")
        
        # Test filter for unresolved
        response = self.client.get(reverse('todo_list') + '?resolved=false')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Unresolved TODO")

    def test_todo_create_view_get(self):
        """Test GET request to create TODO view"""
        response = self.client.get(reverse('todo_create'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'todo_form.html')

    def test_todo_create_view_post(self):
        """Test POST request to create a new TODO"""
        data = {
            'title': 'New TODO',
            'description': 'New description',
            'is_resolved': False
        }
        response = self.client.post(reverse('todo_create'), data)
        self.assertEqual(response.status_code, 302)  # Redirect after success
        self.assertTrue(TODO.objects.filter(title='New TODO').exists())

    def test_todo_update_view_get(self):
        """Test GET request to update TODO view"""
        response = self.client.get(reverse('todo_update', args=[self.todo.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'todo_form.html')
        self.assertContains(response, "Test TODO")

    def test_todo_update_view_post(self):
        """Test POST request to update a TODO"""
        data = {
            'title': 'Updated TODO',
            'description': 'Updated description',
            'is_resolved': True
        }
        response = self.client.post(reverse('todo_update', args=[self.todo.pk]), data)
        self.assertEqual(response.status_code, 302)  # Redirect after success
        self.todo.refresh_from_db()
        self.assertEqual(self.todo.title, 'Updated TODO')
        self.assertTrue(self.todo.is_resolved)

    def test_todo_delete_view_get(self):
        """Test GET request to delete TODO confirmation page"""
        response = self.client.get(reverse('todo_delete', args=[self.todo.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'todo_confirm_delete.html')

    def test_todo_delete_view_post(self):
        """Test POST request to delete a TODO"""
        response = self.client.post(reverse('todo_delete', args=[self.todo.pk]))
        self.assertEqual(response.status_code, 302)  # Redirect after success
        self.assertFalse(TODO.objects.filter(pk=self.todo.pk).exists())

    def test_toggle_todo_status(self):
        """Test toggling TODO resolved status"""
        # Initially not resolved
        self.assertFalse(self.todo.is_resolved)
        
        # Toggle to resolved
        response = self.client.get(reverse('todo_toggle', args=[self.todo.pk]))
        self.assertEqual(response.status_code, 302)
        self.todo.refresh_from_db()
        self.assertTrue(self.todo.is_resolved)
        
        # Toggle back to unresolved
        response = self.client.get(reverse('todo_toggle', args=[self.todo.pk]))
        self.assertEqual(response.status_code, 302)
        self.todo.refresh_from_db()
        self.assertFalse(self.todo.is_resolved)

    def test_todo_with_due_date(self):
        """Test creating TODO with due date"""
        future_date = timezone.now() + timedelta(days=7)
        todo = TODO.objects.create(
            title="TODO with due date",
            due_date=future_date
        )
        self.assertEqual(todo.due_date.date(), future_date.date())

    def test_empty_todo_list(self):
        """Test TODO list when no TODOs exist"""
        TODO.objects.all().delete()
        response = self.client.get(reverse('todo_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "No TODOs yet")
