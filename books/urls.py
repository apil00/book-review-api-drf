from django.urls import path
from . import views

urlpatterns = [
    # function based urls
    #path('books/', views.book_list_create, name='book-list-create'),
    #path('book/<int:pk>/', views.book_detail, name='book-detail'),

    # class based urls
    #path('books/', views.BookListCreateAPIView.as_view(), name='book-list-creat'),
    #path('book/<int:pk>/', views.BookDetailAPIView.as_view(), name='book-detail')
]

# Routers --> for viewsets

from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register('books', views.BookViewSet, basename='book')

urlpatterns = router.urls