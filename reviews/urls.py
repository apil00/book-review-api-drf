from django.urls import path
from . import views

urlpatterns = [
    # function based urls
    #path('reviews/', views.review_list_create, name='review-list-create'),
    #path('review/<int:pk>/', views.review_detail, name='review-detail'),

    # class based urls
    #path('reviews/', views.ReviewListCreateAPIView.as_view(), name='review-list-create'),
    #path('reviews/<int:pk>/', views.ReviewDetailAPIView.as_view(), name='review-detail'),
]

# Routers --> for viewsets
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register('reviews', views.ReviewViewSet, basename='review')

urlpatterns = router.urls