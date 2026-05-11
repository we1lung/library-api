from rest_framework import serializers
from .models import Author


class AuthorSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    name = serializers.CharField(max_length=100)
    email = serializers.EmailField()
    age = serializers.IntegerField(min_value=1, max_value=120)
    created_at = serializers.DateTimeField(read_only=True)

    def validate_email(self, value):
        if Author.objects.filter(email=value).exists():
            raise serializers.ValidationError("Автор с таким email уже существует")
        return value

    def create(self, validated_data):
        return Author.objects.create(**validated_data)