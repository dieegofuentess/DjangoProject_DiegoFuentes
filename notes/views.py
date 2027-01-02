from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from .forms import NoteForm
from .models import Note, Notebook


@login_required  # User must be logged in
def note_list(request):
    # Get only the notes of this user
    notes = Note.objects.filter(owner=request.user)
    # Data for the template
    context = { 'title': 'My Notes',
                'notes': notes }
    return render(request, 'note_list.html', context)


@login_required
def note_create(request):
    # Empty form, or form with the data sent
    form = NoteForm(request.POST or None)
    # Show only the notebooks of this user
    form.fields['notebook'].queryset = Notebook.objects.filter(owner=request.user)

    if form.is_valid():
        note = form.save(commit=False)  # Do not save yet
        note.owner = request.user       # Set the owner
        note.save()                     # Save in the database
        return redirect('note-list')

    context = { 'title': 'New Note',
                'form': form }
    return render(request, 'note_form.html', context)
