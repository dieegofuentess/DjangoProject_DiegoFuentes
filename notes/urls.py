from django.urls import path
from . import views

urlpatterns = [
    # Main page: list of notes
    path('', views.note_list, name='note-list'),
    # Form to create a note
    path('new/', views.note_create, name='note-create'),
]