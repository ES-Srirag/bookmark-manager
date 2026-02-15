"""
Bookmark model for storing bookmarks
"""
from django.db import models
from django.core.validators import URLValidator, MaxLengthValidator
from django.core.exceptions import ValidationError


class Bookmark(models.Model):
    """
    Bookmark model with all required fields
    """
    url = models.URLField(
        max_length=2048,
        validators=[URLValidator()],
        help_text="Must be a valid URL starting with http:// or https://"
    )
    title = models.CharField(
        max_length=200,
        validators=[MaxLengthValidator(200)],
        help_text="Maximum 200 characters"
    )
    description = models.TextField(
        max_length=500,
        blank=True,
        default='',
        validators=[MaxLengthValidator(500)],
        help_text="Optional. Maximum 500 characters"
    )
    tags = models.JSONField(
        default=list,
        blank=True,
        help_text="Array of lowercase strings. Maximum 5 tags"
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        help_text="Automatically set on creation"
    )

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Bookmark'
        verbose_name_plural = 'Bookmarks'

    def __str__(self):
        return self.title

    def clean(self):
        """
        Validate bookmark data
        """
        super().clean()
        
        # Validate tags
        if self.tags:
            if not isinstance(self.tags, list):
                raise ValidationError({'tags': 'Tags must be an array'})
            
            if len(self.tags) > 5:
                raise ValidationError({'tags': 'Maximum 5 tags allowed'})
            
            # Ensure all tags are strings and convert to lowercase
            validated_tags = []
            for tag in self.tags:
                if not isinstance(tag, str):
                    raise ValidationError({'tags': 'All tags must be strings'})
                validated_tags.append(tag.lower().strip())
            
            self.tags = [t for t in validated_tags if t]  # Remove empty strings

    def save(self, *args, **kwargs):
        """
        Override save to ensure validation
        """
        self.full_clean()
        super().save(*args, **kwargs)
