from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from books.models import Book
from django.conf import settings

class Review(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='reviews')
    rating = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        # this ensure that same user cannot have multiple reviews for same book
        constraints = [
            models.UniqueConstraint(fields=['book', 'user'], name='unique_review_per_user_per_book')
        ]


    def __str__(self):
        return f"Review for {self.book.title} by {self.user.username}"
