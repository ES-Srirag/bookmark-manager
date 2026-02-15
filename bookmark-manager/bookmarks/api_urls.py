"""
API URL Configuration
Routes for REST API endpoints
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import BookmarkViewSet

# Create router and register viewsets
router = DefaultRouter()
router.register(r'bookmarks', BookmarkViewSet, basename='bookmark')

urlpatterns = [
    path('', include(router.urls)),
]
