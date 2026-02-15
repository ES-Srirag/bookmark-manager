"""
Unit Tests for Bookmark API
Tests for REST API endpoints
"""
from django.test import TestCase, Client
from django.urls import reverse
from .models import Bookmark
import json


class BookmarkAPITestCase(TestCase):
    """Test cases for Bookmark API endpoints"""

    def setUp(self):
        """Set up test client and sample data"""
        self.client = Client()
        
        # Create sample bookmarks
        self.bookmark1 = Bookmark.objects.create(
            url='https://example.com',
            title='Example Site',
            description='An example website',
            tags=['example', 'test']
        )
        
        self.bookmark2 = Bookmark.objects.create(
            url='https://github.com',
            title='GitHub',
            description='Where software is built',
            tags=['development', 'git']
        )

    def test_get_all_bookmarks(self):
        """Test GET /api/bookmarks - Should return all bookmarks"""
        response = self.client.get('/api/bookmarks/')
        
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.content)
        self.assertEqual(len(data), 2)
        self.assertEqual(data[0]['title'], 'GitHub')  # Most recent first
        self.assertEqual(data[1]['title'], 'Example Site')

    def test_get_bookmarks_filtered_by_tag(self):
        """Test GET /api/bookmarks?tag=development - Should filter by tag"""
        response = self.client.get('/api/bookmarks/?tag=development')
        
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.content)
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]['title'], 'GitHub')

    def test_create_bookmark(self):
        """Test POST /api/bookmarks - Should create a new bookmark"""
        new_bookmark = {
            'url': 'https://python.org',
            'title': 'Python Official',
            'description': 'Python programming language',
            'tags': ['python', 'programming']
        }
        
        response = self.client.post(
            '/api/bookmarks/',
            data=json.dumps(new_bookmark),
            content_type='application/json'
        )
        
        self.assertEqual(response.status_code, 201)
        data = json.loads(response.content)
        self.assertEqual(data['url'], 'https://python.org')
        self.assertEqual(data['title'], 'Python Official')
        self.assertIn('id', data)
        self.assertIn('created_at', data)
        
        # Verify it was actually created
        self.assertEqual(Bookmark.objects.count(), 3)

    def test_create_bookmark_missing_required_fields(self):
        """Test POST /api/bookmarks - Should return 400 for missing fields"""
        invalid_bookmark = {
            'description': 'Missing URL and title'
        }
        
        response = self.client.post(
            '/api/bookmarks/',
            data=json.dumps(invalid_bookmark),
            content_type='application/json'
        )
        
        self.assertEqual(response.status_code, 400)
        data = json.loads(response.content)
        self.assertIn('error', data)

    def test_create_bookmark_invalid_url(self):
        """Test POST /api/bookmarks - Should return 400 for invalid URL"""
        invalid_bookmark = {
            'url': 'not-a-valid-url',
            'title': 'Invalid URL Test'
        }
        
        response = self.client.post(
            '/api/bookmarks/',
            data=json.dumps(invalid_bookmark),
            content_type='application/json'
        )
        
        self.assertEqual(response.status_code, 400)

    def test_create_bookmark_too_many_tags(self):
        """Test POST /api/bookmarks - Should return 400 for more than 5 tags"""
        invalid_bookmark = {
            'url': 'https://example.com',
            'title': 'Too Many Tags',
            'tags': ['tag1', 'tag2', 'tag3', 'tag4', 'tag5', 'tag6']
        }
        
        response = self.client.post(
            '/api/bookmarks/',
            data=json.dumps(invalid_bookmark),
            content_type='application/json'
        )
        
        self.assertEqual(response.status_code, 400)

    def test_update_bookmark(self):
        """Test PUT /api/bookmarks/:id - Should update existing bookmark"""
        updated_data = {
            'url': 'https://example.org',
            'title': 'Updated Example',
            'description': 'Updated description',
            'tags': ['updated']
        }
        
        response = self.client.put(
            f'/api/bookmarks/{self.bookmark1.id}/',
            data=json.dumps(updated_data),
            content_type='application/json'
        )
        
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.content)
        self.assertEqual(data['title'], 'Updated Example')
        self.assertEqual(data['url'], 'https://example.org')

    def test_update_nonexistent_bookmark(self):
        """Test PUT /api/bookmarks/:id - Should return 404 for nonexistent bookmark"""
        updated_data = {
            'url': 'https://example.org',
            'title': 'Updated Example'
        }
        
        response = self.client.put(
            '/api/bookmarks/99999/',
            data=json.dumps(updated_data),
            content_type='application/json'
        )
        
        self.assertEqual(response.status_code, 404)

    def test_delete_bookmark(self):
        """Test DELETE /api/bookmarks/:id - Should delete bookmark"""
        bookmark_id = self.bookmark1.id
        
        response = self.client.delete(f'/api/bookmarks/{bookmark_id}/')
        
        self.assertEqual(response.status_code, 204)
        self.assertEqual(Bookmark.objects.count(), 1)
        self.assertFalse(Bookmark.objects.filter(id=bookmark_id).exists())

    def test_delete_nonexistent_bookmark(self):
        """Test DELETE /api/bookmarks/:id - Should return 404 for nonexistent bookmark"""
        response = self.client.delete('/api/bookmarks/99999/')
        
        self.assertEqual(response.status_code, 404)

    def test_tags_converted_to_lowercase(self):
        """Test that tags are automatically converted to lowercase"""
        new_bookmark = {
            'url': 'https://test.com',
            'title': 'Test Tags',
            'tags': ['Python', 'Django', 'REST']
        }
        
        response = self.client.post(
            '/api/bookmarks/',
            data=json.dumps(new_bookmark),
            content_type='application/json'
        )
        
        self.assertEqual(response.status_code, 201)
        data = json.loads(response.content)
        self.assertEqual(data['tags'], ['python', 'django', 'rest'])


class BookmarkModelTestCase(TestCase):
    """Test cases for Bookmark model"""

    def test_bookmark_creation(self):
        """Test creating a bookmark"""
        bookmark = Bookmark.objects.create(
            url='https://test.com',
            title='Test Bookmark',
            description='Test description',
            tags=['test']
        )
        
        self.assertIsNotNone(bookmark.id)
        self.assertIsNotNone(bookmark.created_at)
        self.assertEqual(str(bookmark), 'Test Bookmark')

    def test_bookmark_without_optional_fields(self):
        """Test creating bookmark without optional fields"""
        bookmark = Bookmark.objects.create(
            url='https://test.com',
            title='Minimal Bookmark'
        )
        
        self.assertEqual(bookmark.description, '')
        self.assertEqual(bookmark.tags, [])

    def test_bookmark_ordering(self):
        """Test that bookmarks are ordered by created_at descending"""
        bookmark1 = Bookmark.objects.create(
            url='https://first.com',
            title='First'
        )
        bookmark2 = Bookmark.objects.create(
            url='https://second.com',
            title='Second'
        )
        
        bookmarks = Bookmark.objects.all()
        self.assertEqual(bookmarks[0].title, 'Second')
        self.assertEqual(bookmarks[1].title, 'First')
