"""
Frontend URL Configuration
Routes for serving HTML templates
"""
from django.urls import path
from .frontend_views import BookmarkListView

app_name = 'bookmarks'

urlpatterns = [
    path('', BookmarkListView.as_view(), name='index'),
]
