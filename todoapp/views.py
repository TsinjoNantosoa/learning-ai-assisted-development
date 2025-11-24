from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import TODO
from django import forms


class TODOForm(forms.ModelForm):
    """Form for creating and updating TODO items"""
    class Meta:
        model = TODO
        fields = ['title', 'description', 'due_date', 'is_resolved']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter TODO title'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Enter description'}),
            'due_date': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'is_resolved': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class TODOListView(ListView):
    """View to display all TODO items"""
    model = TODO
    template_name = 'home.html'
    context_object_name = 'todos'
    
    def get_queryset(self):
        queryset = super().get_queryset()
        # Filter by resolved status if requested
        resolved = self.request.GET.get('resolved')
        if resolved == 'true':
            queryset = queryset.filter(is_resolved=True)
        elif resolved == 'false':
            queryset = queryset.filter(is_resolved=False)
        return queryset


class TODOCreateView(CreateView):
    """View to create a new TODO item"""
    model = TODO
    form_class = TODOForm
    template_name = 'todo_form.html'
    success_url = reverse_lazy('todo_list')


class TODOUpdateView(UpdateView):
    """View to update an existing TODO item"""
    model = TODO
    form_class = TODOForm
    template_name = 'todo_form.html'
    success_url = reverse_lazy('todo_list')


class TODODeleteView(DeleteView):
    """View to delete a TODO item"""
    model = TODO
    template_name = 'todo_confirm_delete.html'
    success_url = reverse_lazy('todo_list')


def toggle_todo_status(request, pk):
    """Toggle the resolved status of a TODO item"""
    todo = get_object_or_404(TODO, pk=pk)
    todo.is_resolved = not todo.is_resolved
    todo.save()
    return redirect('todo_list')
