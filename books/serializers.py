from rest_framework import serializers
from .models import Book
from reviews.serializers import ReviewSerializer

class BookListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = ['id', 'title', 'author']

class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = ['id', 'title', 'author', 'description', 'published_date', 'created_at']
        read_only_fields = ['id', 'created_at']


class BookDetailSerializer(serializers.ModelSerializer):
    reviews = ReviewSerializer(many=True, read_only=True)

    class Meta:
        model = Book
        fields = ['id', 'title', 'author', 'description', 'published_date', 'created_at', 'reviews']
        read_only_fields = ['id', 'created_at']