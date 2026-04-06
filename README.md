# Book Review API

A RESTful API built using Django and Django REST Framework for managing books and user reviews.

## Features

- User registration and token-based login
- Public book listing and detail endpoints
- Admin-only book creation, update, and deletion
- Authenticated users can create reviews
- Review ownership protection (only owner/admin can edit or delete)
- Search, filter, ordering, and pagination support
- Custom endpoints for recent books and book-specific reviews
- Validation for duplicate reviews and rating limits

## Tech Stack

- Python
- Django
- Django REST Framework
- SQLite (development)
- Token Authentication

## Project Structure

- `books/` - book model, serializers, permissions, views
- `reviews/` - review model, serializers, permissions, views
- `users/` - registration and authentication endpoints
- `config/` - project settings and root URLs

## API Endpoints

### Authentication
- `POST /api/auth/register/` - register a new user
- `POST /api/auth/login/` - login and receive token
- `GET /api/auth/me/` - get current authenticated user

### Books
- `GET /api/books/` - list books
- `POST /api/books/` - create book (admin only)
- `GET /api/books/{id}/` - retrieve book details
- `PUT /api/books/{id}/` - update book (admin only)
- `PATCH /api/books/{id}/` - partial update book (admin only)
- `DELETE /api/books/{id}/` - delete book (admin only)
- `GET /api/books/{id}/reviews/` - get reviews for a book
- `GET /api/books/recent/` - list recent books

### Reviews
- `GET /api/reviews/` - list reviews
- `POST /api/reviews/` - create review (authenticated users only)
- `GET /api/reviews/{id}/` - retrieve review
- `PUT /api/reviews/{id}/` - update review (owner/admin only)
- `PATCH /api/reviews/{id}/` - partial update review (owner/admin only)
- `DELETE /api/reviews/{id}/` - delete review (owner/admin only)

## Query Features

### Books
- Filter by author: `/api/books/?author=James Clear`
- Search: `/api/books/?search=habit`
- Order: `/api/books/?ordering=-created_at`
- Pagination: `/api/books/?page=2`

### Reviews
- Filter by book: `/api/reviews/?book=1`
- Filter by rating: `/api/reviews/?rating=5`
- Search: `/api/reviews/?search=amazing`
- Order: `/api/reviews/?ordering=-rating`

## Installation

```bash
git clone <your-repo-url>
cd book-review-api
python -m venv venv
source venv/bin/activate   # On Windows use venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver