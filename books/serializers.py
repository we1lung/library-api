from rest_framework import serializers
from .models import Book
from authors.models import Author


class BookSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    title = serializers.CharField(max_length=200)
    description = serializers.CharField()
    price = serializers.DecimalField(max_digits=10, decimal_places=2, min_value=0)
    is_published = serializers.BooleanField(default=False)
    author = serializers.IntegerField(source='author_id')  # ← исправлено
    created_at = serializers.DateTimeField(read_only=True)

    def validate_author(self, value):
        if not Author.objects.filter(id=value).exists():
            raise serializers.ValidationError("Автор с таким ID не найден")
        return value

    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError("Цена должна быть больше нуля")
        return value

    def create(self, validated_data):
        return Book.objects.create(**validated_data)

    def update(self, instance, validated_data):
        instance.author_id = validated_data.get('author_id', instance.author_id)
        instance.title = validated_data.get('title', instance.title)
        instance.description = validated_data.get('description', instance.description)
        instance.price = validated_data.get('price', instance.price)
        instance.is_published = validated_data.get('is_published', instance.is_published)
        instance.save()
        return instance