from django.shortcuts import get_object_or_404
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Note
from .serializers import NoteSerializer


class NoteListAPIView(APIView):
   
    def get(self, request):
        notes = Note.objects.order_by("-created_at")
        serializer = NoteSerializer(notes, many=True)
        return Response(serializer.data)

   
    def post(self, request):
        serializer = NoteSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class NoteDeleteAPIView(APIView):
    def delete(self, request, pk):
        note = get_object_or_404(Note, pk=pk)
        note.delete()
        return Response({"message": "Deleted"}, status=status.HTTP_200_OK)
