from django.urls import path
from .views import NoteListAPIView, NoteDeleteAPIView

urlpatterns = [
    path("notes/", NoteListAPIView.as_view(), name="notes-get-post"),
    path("notes/<int:pk>/", NoteDeleteAPIView.as_view(), name="notes-delete"),
]
