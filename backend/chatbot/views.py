from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .serializers import ChatQuerySerializer
from .rag_manager import get_pipeline, clear_pipeline


class ChatView(APIView):
    def post(self, request):
        serializer = ChatQuerySerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        question = serializer.validated_data["question"]
        session_id = serializer.validated_data.get("session_id") or "default"

        pipeline = get_pipeline(session_id)

        try:
            result = pipeline.ask(question)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        return Response(result)  # already has answer, sources, num_chunks_used


class ClearMemoryView(APIView):
    def post(self, request):
        session_id = request.data.get("session_id", "default")
        clear_pipeline(session_id)
        return Response({"status": "cleared"})
