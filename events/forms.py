from django import forms
from .models import Category, Event

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name', 'description']  

class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['name', 'description', 'date', 'category']  
