from rest_framework import serializers

class ChatQuerySerializer(serializers.Serializer):
    question = serializers.CharField()
    session_id = serializers.CharField(required=False, allow_blank=True)

class DocumentUploadSerializer(serializers.Serializer):
    file = serializers.FileField()