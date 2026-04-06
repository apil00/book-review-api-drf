from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    # all api end point
    path('api/', include('books.urls')),
    path('api/', include('reviews.urls')),
    path('api/auth/', include('users.urls'))
]
