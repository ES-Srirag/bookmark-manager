# Bookmark Manager

A full-featured bookmark management web application built with Django and Django REST Framework. Features a REST API backend and a modern, responsive frontend with dark mode support.

## Features

### Core Features
- ✅ **Complete REST API** with proper HTTP status codes (200, 201, 400, 404)
- ✅ **CRUD Operations** - Create, Read, Update, Delete bookmarks
- ✅ **Tag Filtering** - Filter bookmarks by tags
- ✅ **Real-time Search** - Search bookmarks by title or URL
- ✅ **Input Validation** - Client and server-side validation
- ✅ **Error Handling** - User-friendly error messages
- ✅ **Seed Data** - 6 pre-loaded bookmarks on first run

### Bonus Features
- 🎨 **Dark Mode Toggle** - Persistent dark mode with localStorage
- 🔒 **Rate Limiting** - API rate limiting (100 requests/minute)
- 🧪 **Unit Tests** - Comprehensive test coverage for API endpoints
- 🎯 **Automatic Title Fetching** - Fetches page titles from URLs (optional)
- 📱 **Responsive Design** - Mobile-friendly interface

## Technology Stack

**Backend:**
- Django 4.2.7
- Django REST Framework 3.14.0
- SQLite database

**Frontend:**
- Vanilla JavaScript (ES6+)
- HTML5 & CSS3
- No external JavaScript libraries required

## Project Structure

```
bookmark-manager/
├── bookmarks/                      # Main Django app
│   ├── management/
│   │   └── commands/
│   │       └── seed_bookmarks.py   # Database seeding command
│   ├── migrations/                 # Database migrations
│   ├── admin.py                    # Django admin configuration
│   ├── apps.py                     # App configuration
│   ├── models.py                   # Bookmark model
│   ├── serializers.py              # DRF serializers
│   ├── views.py                    # API views
│   ├── api_urls.py                 # API URL routing
│   ├── urls.py                     # Frontend URL routing
│   ├── frontend_views.py           # Frontend template views
│   └── tests.py                    # Unit tests
├── bookmarkproject/                # Django project settings
│   ├── settings.py                 # Project settings
│   ├── urls.py                     # Main URL configuration
│   └── wsgi.py                     # WSGI configuration
├── templates/
│   └── bookmarks/
│       └── index.html              # Main frontend template
├── manage.py                       # Django management script
├── requirements.txt                # Python dependencies
├── start.sh                        # Startup script
└── README.md                       # This file
```

## Data Model

### Bookmark

| Field | Type | Constraints |
|-------|------|-------------|
| id | Integer | Auto-generated, primary key |
| url | String | Required, valid URL (http/https) |
| title | String | Required, max 200 characters |
| description | String | Optional, max 500 characters |
| tags | JSON Array | Optional, max 5 lowercase strings |
| created_at | DateTime | Auto-generated (ISO 8601 format) |

## API Endpoints

All API endpoints are prefixed with `/api/`

### GET /api/bookmarks/
Get all bookmarks, optionally filtered by tag.

**Query Parameters:**
- `tag` (optional) - Filter by specific tag

**Response:** `200 OK`
```json
[
  {
    "id": 1,
    "url": "https://github.com",
    "title": "GitHub",
    "description": "Where software is built",
    "tags": ["development", "git"],
    "created_at": "2024-01-15T10:30:00Z"
  }
]
```

### POST /api/bookmarks/
Create a new bookmark.

**Request Body:**
```json
{
  "url": "https://example.com",
  "title": "Example Site",
  "description": "Optional description",
  "tags": ["example", "test"]
}
```

**Response:** `201 Created`
```json
{
  "id": 7,
  "url": "https://example.com",
  "title": "Example Site",
  "description": "Optional description",
  "tags": ["example", "test"],
  "created_at": "2024-01-20T14:25:00Z"
}
```

**Error Response:** `400 Bad Request`
```json
{
  "error": "Validation failed",
  "details": {
    "url": ["This field is required."]
  }
}
```

### PUT /api/bookmarks/:id/
Update an existing bookmark.

**Request Body:** Same as POST

**Response:** `200 OK` - Returns updated bookmark

**Error Responses:**
- `404 Not Found` - Bookmark doesn't exist
- `400 Bad Request` - Validation failed

### DELETE /api/bookmarks/:id/
Delete a bookmark.

**Response:** `204 No Content`

**Error Response:** `404 Not Found`

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Quick Start

1. **Clone or download the project**
```bash
cd bookmark-manager
```

2. **Run the startup script**
```bash
./start.sh
```

This script will:
- Create a virtual environment
- Install all dependencies
- Run database migrations
- Seed the database with sample bookmarks
- Start the development server

3. **Access the application**
- Frontend: http://localhost:8000
- API: http://localhost:8000/api/bookmarks/
- Admin: http://localhost:8000/admin/ (optional)

### Manual Setup

If you prefer to set up manually:

```bash
# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Seed database
python manage.py seed_bookmarks

# Start server
python manage.py runserver
```

## Usage

### Frontend Interface

1. **Add a Bookmark**
   - Fill in the URL (required) and Title (required)
   - Optionally add a description and tags (comma-separated)
   - Click "Add Bookmark"

2. **Search Bookmarks**
   - Type in the search box to filter by title or URL in real-time

3. **Filter by Tag**
   - Click any tag to filter bookmarks with that tag
   - Click the × button to clear the filter

4. **Edit a Bookmark**
   - Click "Edit" on any bookmark card
   - Modify the fields and click "Update Bookmark"
   - Click "Cancel" to abort editing

5. **Delete a Bookmark**
   - Click "Delete" on any bookmark card
   - Confirm the deletion in the dialog

6. **Toggle Dark Mode**
   - Click the 🌙/☀️ button in the header
   - Your preference is saved automatically

### API Usage

You can interact with the API using curl, Postman, or any HTTP client:

```bash
# Get all bookmarks
curl http://localhost:8000/api/bookmarks/

# Get bookmarks filtered by tag
curl http://localhost:8000/api/bookmarks/?tag=python

# Create a bookmark
curl -X POST http://localhost:8000/api/bookmarks/ \
  -H "Content-Type: application/json" \
  -d '{
    "url": "https://python.org",
    "title": "Python",
    "tags": ["python", "programming"]
  }'

# Update a bookmark
curl -X PUT http://localhost:8000/api/bookmarks/1/ \
  -H "Content-Type: application/json" \
  -d '{
    "url": "https://python.org",
    "title": "Python Official Site",
    "tags": ["python"]
  }'

# Delete a bookmark
curl -X DELETE http://localhost:8000/api/bookmarks/1/
```

## Running Tests

Run the unit tests:

```bash
python manage.py test bookmarks
```

Run specific test:

```bash
python manage.py test bookmarks.tests.BookmarkAPITestCase.test_create_bookmark
```

Run with verbose output:

```bash
python manage.py test bookmarks --verbosity=2
```

## Design Choices

### Backend Architecture

1. **Django REST Framework**
   - Chosen for robust API development with built-in serialization and validation
   - ViewSets provide clean, RESTful endpoint structure
   - Built-in rate limiting support

2. **SQLite Database**
   - Simple, file-based database perfect for this use case
   - No external database server required
   - Easy to backup and migrate

3. **Model Validation**
   - Double validation (model level + serializer level)
   - Ensures data integrity throughout the application

4. **Separation of Concerns**
   - API endpoints (`/api/`) completely separated from frontend (`/`)
   - Clear separation between business logic (models), data serialization (serializers), and presentation (views)

### Frontend Architecture

1. **Vanilla JavaScript**
   - No build tools or frameworks required
   - Lightweight and fast
   - Easy to understand and modify

2. **Single Page Application Approach**
   - Dynamic content loading without page refreshes
   - Better user experience
   - Efficient API usage

3. **CSS Variables for Theming**
   - Easy dark mode implementation
   - Consistent styling throughout
   - Simple to customize

4. **Client-side Validation**
   - Immediate feedback to users
   - Reduces unnecessary API calls
   - Server-side validation still enforced for security

### Error Handling

1. **User-Friendly Messages**
   - API errors are caught and displayed in a readable format
   - Success messages provide positive feedback

2. **Proper HTTP Status Codes**
   - 200 OK - Successful GET/PUT
   - 201 Created - Successful POST
   - 204 No Content - Successful DELETE
   - 400 Bad Request - Validation errors
   - 404 Not Found - Resource doesn't exist
   - 429 Too Many Requests - Rate limit exceeded

## Development Time

This implementation took approximately **60 minutes** to complete, including:
- Backend API development (25 min)
- Frontend development (20 min)
- Testing and bug fixes (10 min)
- Documentation (5 min)

## Future Enhancements

Potential improvements for a production system:

- User authentication and authorization
- Bookmark folders/categories
- Import/export functionality (JSON, HTML)
- Full-text search with Elasticsearch
- Bookmark sharing between users
- Browser extension for quick bookmarking
- Pagination for large bookmark collections
- Bookmark screenshots/thumbnails
- Duplicate detection
- Broken link checker

## Troubleshooting

### Port Already in Use
If port 8000 is already in use:
```bash
python manage.py runserver 8080
```

### Module Not Found Errors
Ensure virtual environment is activated:
```bash
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Database Issues
Reset the database:
```bash
rm db.sqlite3
python manage.py migrate
python manage.py seed_bookmarks
```

## License

This project is provided as-is for evaluation purposes.

## Author

Created as a technical assessment project demonstrating full-stack development skills with Django.
