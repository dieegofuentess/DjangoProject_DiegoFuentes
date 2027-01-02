from django import forms

from .models import Note


class NoteForm(forms.ModelForm):
    class Meta:
        model = Note
        # Fields the user can fill in
        fields = ['title', 'content', 'notebook']