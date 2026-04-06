from rest_framework import serializers
from .models import Review

class ReviewSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Review
        fields = ['id', 'book', 'user', 'rating', 'comment', 'created_at']
        read_only_fields = ['id', 'user', 'created_at']

    def validate_rating(self, value):
        if value < 1 or value > 5:
            raise serializers.ValidationError("Rating must be between 1 and 5.")
        return value

    def validate(self, data):
        comment = data.get('comment', '').strip()
        if not comment:
            raise serializers.ValidationError({"comment": "Comment cannot be empty."})

        request = self.context.get('request')
        book = data.get('book')

        if request and request.user and request.user.is_authenticated:
            if self.instance is None:
                if Review.objects.filter(book=book, user=request.user).exists():
                    raise serializers.ValidationError(
                        {"non_field_errors": "You have already reviewed this book."}
                    )

        return data