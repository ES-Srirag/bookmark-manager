"""
Admin configuration for Bookmark model
"""
from django.contrib import admin
from .models import Bookmark


@admin.register(Bookmark)
class BookmarkAdmin(admin.ModelAdmin):
    """
    Admin interface for managing bookmarks
    """
    list_display = ('title', 'url', 'created_at', 'tags_display')
    list_filter = ('created_at',)
    search_fields = ('title', 'url', 'description')
    ordering = ('-created_at',)
    
    def tags_display(self, obj):
        """Display tags as comma-separated string"""
        return ', '.join(obj.tags) if obj.tags else '-'
    
    tags_display.short_description = 'Tags'
