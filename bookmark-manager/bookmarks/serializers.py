"""
Serializers for Bookmark API
"""
from rest_framework import serializers
from .models import Bookmark
import requests
from urllib.parse import urlparse


class BookmarkSerializer(serializers.ModelSerializer):
    """
    Serializer for Bookmark model with validation
    """
    created_at = serializers.DateTimeField(
        format='%Y-%m-%dT%H:%M:%SZ',
        read_only=True,
    )
    
    class Meta:
        model = Bookmark
        fields = ['id', 'url', 'title', 'description', 'tags', 'created_at']
        read_only_fields = ['id', 'created_at']

    def validate_url(self, value):
        """
        Validate URL format
        """
        if not value:
            raise serializers.ValidationError("URL is required")
        
        parsed = urlparse(value)
        if parsed.scheme not in ['http', 'https']:
            raise serializers.ValidationError(
                "Invalid URL format. Must start with http:// or https://"
            )
        
        if not parsed.netloc:
            raise serializers.ValidationError("Invalid URL format")
        
        return value

    def validate_title(self, value):
        """
        Validate title
        """
        if not value:
            raise serializers.ValidationError("Title is required")
        
        if len(value) > 200:
            raise serializers.ValidationError("Title must be maximum 200 characters")
        
        return value

    def validate_description(self, value):
        """
        Validate description
        """
        if value and len(value) > 500:
            raise serializers.ValidationError("Description must be maximum 500 characters")
        
        return value

    def validate_tags(self, value):
        """
        Validate tags array
        """
        if value is None:
            return []
        
        if not isinstance(value, list):
            raise serializers.ValidationError("Tags must be an array")
        
        if len(value) > 5:
            raise serializers.ValidationError("Maximum 5 tags allowed")
        
        # Ensure all tags are strings and convert to lowercase
        validated_tags = []
        for i, tag in enumerate(value):
            if not isinstance(tag, str):
                raise serializers.ValidationError(f"Tag at index {i} must be a string")
            tag_clean = tag.lower().strip()
            if tag_clean:
                validated_tags.append(tag_clean)
        
        return validated_tags

    def fetch_page_title(self, url):
        """
        Bonus feature: Fetch page title automatically
        """
        try:
            response = requests.get(url, timeout=5, headers={
                'User-Agent': 'Mozilla/5.0 (compatible; BookmarkManager/1.0)'
            })
            if response.status_code == 200:
                import re
                match = re.search(r'<title[^>]*>([^<]+)</title>', response.text, re.IGNORECASE)
                if match:
                    return match.group(1).strip()
        except:
            pass
        return None

    def create(self, validated_data):
        """
        Create bookmark with automatic title fetching if not provided
        """
        # Bonus feature: Auto-fetch title if empty or not provided
        if not validated_data.get('title') or validated_data['title'] == '':
            fetched_title = self.fetch_page_title(validated_data['url'])
            if fetched_title:
                validated_data['title'] = fetched_title[:200]  # Ensure max length
        
        return super().create(validated_data)
