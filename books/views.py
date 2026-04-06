from .models import Book
from .serializers import BookListSerializer, BookSerializer, BookDetailSerializer
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view
from django.shortcuts import get_object_or_404
from .permissions import IsAdminOrReadOnly

'''
# Function based API
@api_view(['GET', 'POST'])
def book_list_create(request):
    if request.method == 'GET':
        books = Book.objects.all()
        serializer = BookSerializer(books, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    elif request.method == 'POST':
        serializer = BookSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET','PUT', 'PATCH', 'DELETE'])
def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)

    if request.method == 'GET':
        serializer = BookDetailSerializer(book)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    elif request.method == 'PUT':
        serializer = BookSerializer(instance=book, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method == 'PATCH':
        serializer = BookSerializer(instance=book, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method == 'DELETE':
        book.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
'''
'''
###############################################################
# Class Based API Creation --> APIView
from rest_framework.views import APIView

class BookListCreateAPIView(APIView):

    def get(self, request):
        books = Book.objects.all()
        serializer = BookSerializer(books, many=True)
        return Response(serializer.data)
    
    def post(self, request):
        serializer = BookSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)
    
class BookDetailAPIView(APIView):

    def get_object(self, pk):
        return get_object_or_404(Book, pk=pk)

    def get(self, request, pk):
        book = self.get_object(pk)
        serializer = BookDetailSerializer(book)
        return Response(serializer.data)
    
    def put(self, request, pk):
        book = self.get_object(pk)
        serializer = BookSerializer(instance=book, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)
    
    def patch(self, request, pk):
        book = self.get_object(pk)
        serializer = BookSerializer(instance=book, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)
    
    def delete(self, request, pk):
        book = self.get_object(pk)
        book.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
'''

'''
# Generic View
from rest_framework import generics
class BookListCreateAPIView(generics.ListCreateAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer

class BookDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Book.objects.all()

    def get_serializer_class(self):
        if self.request.method == 'GET':
            return BookDetailSerializer
        return BookSerializer
    
    lookup_field = 'pk'

'''

# ViewSet --> ModelViewset
from rest_framework import viewsets, filters
from rest_framework.decorators import action
from reviews.serializers import ReviewSerializer

class BookViewSet(viewsets.ModelViewSet):
    #queryset = Book.objects.all()
    permission_classes = [IsAdminOrReadOnly]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['title', 'author', 'description']
    ordering_fields = ['published_date', 'created_at', 'title']
    ordering = ['-created_at']

    # manual filtering
    def get_queryset(self):
        queryset = Book.objects.all()

        author = self.request.query_params.get('author')
        title = self.request.query_params.get('title')
        published_date = self.request.query_params.get('published_date')

        if author:
            queryset = queryset.filter(author_iexact=author)
        
        if title:
            queryset = queryset.filter(title_icontains=title)

        if published_date:
            queryset = queryset.filter(published_date=published_date)
        
        return queryset

    def get_serializer_class(self):
        if self.action == 'list':
            return BookListSerializer
        elif self.action == 'retrieve':
            return BookDetailSerializer
        return BookSerializer
    
    # get reviews for book 1.
    @action(detail=True, methods=['get']) # detail=True works on a single object --> Detail Action
    def reviews(self, request, pk=None):
        book = self.get_object()
        serializer = ReviewSerializer(book.reviews.all(), many=True)
        return Response(serializer.data)
    
    # get all top rated books
    @action(detail=False, methods=['get']) # detail=False works on whole collection --> List Action
    def recent(self, request):
        books = Book.objects.order_by('-created_at')
        page = self.paginate_queryset(books)
        if page is not None:
            serializer = BookListSerializer(page, many=True)
            return self.get_paginated_response(serializer.data)

        serializer = BookListSerializer(books, many=True)
        return Response(serializer.data)

