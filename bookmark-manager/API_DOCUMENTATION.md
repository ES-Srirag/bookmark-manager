# Bookmark Manager API Documentation

## Base URL
```
http://localhost:8000/api
```

## Endpoints

### 1. List All Bookmarks
**GET** `/bookmarks/`

Returns all bookmarks in the system.

**Query Parameters:**
- `tag` (optional) - Filter bookmarks by tag

**Example Requests:**
```bash
# Get all bookmarks
curl http://localhost:8000/api/bookmarks/

# Filter by tag
curl http://localhost:8000/api/bookmarks/?tag=python
```

**Success Response (200 OK):**
```json
[
  {
    "id": 1,
    "url": "https://github.com",
    "title": "GitHub",
    "description": "Where software is built",
    "tags": ["development", "git"],
    "created_at": "2024-01-15T10:30:00Z"
  },
  {
    "id": 2,
    "url": "https://python.org",
    "title": "Python",
    "description": "Python programming language",
    "tags": ["python", "programming"],
    "created_at": "2024-01-16T14:20:00Z"
  }
]
```

---

### 2. Create Bookmark
**POST** `/bookmarks/`

Creates a new bookmark.

**Request Body:**
```json
{
  "url": "https://example.com",
  "title": "Example Site",
  "description": "An example website",
  "tags": ["example", "test"]
}
```

**Required Fields:**
- `url` - Must be valid HTTP/HTTPS URL
- `title` - Max 200 characters

**Optional Fields:**
- `description` - Max 500 characters
- `tags` - Array of strings, max 5 tags

**Example Request:**
```bash
curl -X POST http://localhost:8000/api/bookmarks/ \
  -H "Content-Type: application/json" \
  -d '{
    "url": "https://example.com",
    "title": "Example Site",
    "description": "An example website",
    "tags": ["example", "test"]
  }'
```

**Success Response (201 Created):**
```json
{
  "id": 7,
  "url": "https://example.com",
  "title": "Example Site",
  "description": "An example website",
  "tags": ["example", "test"],
  "created_at": "2024-01-20T14:25:00Z"
}
```

**Error Response (400 Bad Request):**
```json
{
  "error": "Validation failed",
  "details": {
    "url": ["This field is required."],
    "title": ["This field is required."]
  }
}
```

**Validation Errors:**
- Missing required fields (url, title)
- Invalid URL format
- Title exceeds 200 characters
- Description exceeds 500 characters
- More than 5 tags
- Tags not strings

---

### 3. Update Bookmark
**PUT** `/bookmarks/{id}/`

Updates an existing bookmark. All fields must be provided.

**URL Parameters:**
- `id` - Bookmark ID

**Request Body:** Same as Create Bookmark

**Example Request:**
```bash
curl -X PUT http://localhost:8000/api/bookmarks/1/ \
  -H "Content-Type: application/json" \
  -d '{
    "url": "https://github.com",
    "title": "GitHub - Updated",
    "description": "Updated description",
    "tags": ["git", "development"]
  }'
```

**Success Response (200 OK):**
```json
{
  "id": 1,
  "url": "https://github.com",
  "title": "GitHub - Updated",
  "description": "Updated description",
  "tags": ["git", "development"],
  "created_at": "2024-01-15T10:30:00Z"
}
```

**Error Responses:**

**404 Not Found:**
```json
{
  "error": "Bookmark not found"
}
```

**400 Bad Request:**
```json
{
  "error": "Validation failed",
  "details": {
    "url": ["Enter a valid URL."]
  }
}
```

---

### 4. Delete Bookmark
**DELETE** `/bookmarks/{id}/`

Deletes a bookmark.

**URL Parameters:**
- `id` - Bookmark ID

**Example Request:**
```bash
curl -X DELETE http://localhost:8000/api/bookmarks/1/
```

**Success Response (204 No Content):**
No response body.

**Error Response (404 Not Found):**
```json
{
  "error": "Bookmark not found"
}
```

---

## Rate Limiting

The API implements rate limiting to prevent abuse:
- **Limit:** 100 requests per minute
- **Scope:** Per IP address

**Rate Limit Exceeded Response (429 Too Many Requests):**
```json
{
  "detail": "Request was throttled. Expected available in 45 seconds."
}
```

---

## Data Validation

### URL Validation
- Must start with `http://` or `https://`
- Must have a valid domain

Valid:
- `https://example.com`
- `http://subdomain.example.com/path`

Invalid:
- `example.com` (missing protocol)
- `ftp://example.com` (wrong protocol)
- `not-a-url`

### Title Validation
- Required field
- Maximum 200 characters
- Cannot be empty string

### Description Validation
- Optional field
- Maximum 500 characters

### Tags Validation
- Optional field
- Must be array of strings
- Maximum 5 tags
- Automatically converted to lowercase
- Empty strings removed

---

## Common Use Cases

### Get All Python-Related Bookmarks
```bash
curl http://localhost:8000/api/bookmarks/?tag=python
```

### Add Multiple Tags
```bash
curl -X POST http://localhost:8000/api/bookmarks/ \
  -H "Content-Type: application/json" \
  -d '{
    "url": "https://docs.python.org",
    "title": "Python Documentation",
    "tags": ["python", "documentation", "reference"]
  }'
```

### Update Only Specific Fields
Use PUT with all fields (required by REST standards):
```bash
curl -X PUT http://localhost:8000/api/bookmarks/1/ \
  -H "Content-Type: application/json" \
  -d '{
    "url": "https://github.com",
    "title": "GitHub - New Title",
    "description": "",
    "tags": []
  }'
```

### Batch Delete
Loop through IDs:
```bash
for id in 1 2 3; do
  curl -X DELETE http://localhost:8000/api/bookmarks/$id/
done
```

---

## Error Codes Summary

| Code | Meaning | When It Occurs |
|------|---------|----------------|
| 200 | OK | Successful GET or PUT |
| 201 | Created | Successful POST |
| 204 | No Content | Successful DELETE |
| 400 | Bad Request | Validation failed |
| 404 | Not Found | Resource doesn't exist |
| 429 | Too Many Requests | Rate limit exceeded |

---

## Testing the API

### Using curl
```bash
# Create
curl -X POST http://localhost:8000/api/bookmarks/ \
  -H "Content-Type: application/json" \
  -d '{"url":"https://test.com","title":"Test"}'

# Read
curl http://localhost:8000/api/bookmarks/

# Update
curl -X PUT http://localhost:8000/api/bookmarks/1/ \
  -H "Content-Type: application/json" \
  -d '{"url":"https://test.com","title":"Updated"}'

# Delete
curl -X DELETE http://localhost:8000/api/bookmarks/1/
```

### Using Python
```python
import requests

BASE_URL = 'http://localhost:8000/api/bookmarks/'

# Create
response = requests.post(BASE_URL, json={
    'url': 'https://example.com',
    'title': 'Example',
    'tags': ['test']
})
print(response.status_code, response.json())

# Read
response = requests.get(BASE_URL)
bookmarks = response.json()

# Update
response = requests.put(f'{BASE_URL}1/', json={
    'url': 'https://example.com',
    'title': 'Updated Example',
    'tags': ['test', 'updated']
})

# Delete
response = requests.delete(f'{BASE_URL}1/')
```

### Using JavaScript (fetch)
```javascript
const BASE_URL = 'http://localhost:8000/api/bookmarks/';

// Create
fetch(BASE_URL, {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({
    url: 'https://example.com',
    title: 'Example',
    tags: ['test']
  })
})
.then(r => r.json())
.then(console.log);

// Read
fetch(BASE_URL)
  .then(r => r.json())
  .then(console.log);

// Update
fetch(`${BASE_URL}1/`, {
  method: 'PUT',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({
    url: 'https://example.com',
    title: 'Updated',
    tags: ['test']
  })
})
.then(r => r.json())
.then(console.log);

// Delete
fetch(`${BASE_URL}1/`, {method: 'DELETE'})
  .then(r => console.log(r.status));
```
