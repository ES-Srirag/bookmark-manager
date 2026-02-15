"""
REST API Views for Bookmark management
"""
from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from django.db.models import Q
from .models import Bookmark
from .serializers import BookmarkSerializer


class BookmarkViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Bookmark CRUD operations
    Handles all REST API endpoints
    """
    queryset = Bookmark.objects.all()
    serializer_class = BookmarkSerializer

    def get_queryset(self):
        """
        Optionally filter bookmarks by tag query parameter
        GET /api/bookmarks?tag=value
        """
        queryset = Bookmark.objects.all()
        tag = self.request.query_params.get('tag', None)
        
        if tag:
            # Filter bookmarks that have the specified tag
            queryset = queryset.filter(tags__contains=[tag.lower()])
        
        return queryset

    def list(self, request, *args, **kwargs):
        """
        GET /api/bookmarks
        Return all bookmarks, optionally filtered by tag
        """
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def create(self, request, *args, **kwargs):
        """
        POST /api/bookmarks
        Create a new bookmark
        Returns 201 on success, 400 on validation error
        """
        serializer = self.get_serializer(data=request.data)
        
        if serializer.is_valid():
            self.perform_create(serializer)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        # Return detailed validation errors
        return Response(
            {
                'error': 'Validation failed',
                'details': serializer.errors
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    def update(self, request, *args, **kwargs):
        """
        PUT /api/bookmarks/:id
        Update an existing bookmark
        Returns 200 on success, 404 if not found, 400 on validation error
        """
        try:
            instance = self.get_object()
        except Bookmark.DoesNotExist:
            return Response(
                {'error': 'Bookmark not found'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        serializer = self.get_serializer(instance, data=request.data, partial=False)
        
        if serializer.is_valid():
            self.perform_update(serializer)
            return Response(serializer.data, status=status.HTTP_200_OK)
        
        return Response(
            {
                'error': 'Validation failed',
                'details': serializer.errors
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    def partial_update(self, request, *args, **kwargs):
        """
        PATCH /api/bookmarks/:id (optional)
        Partially update a bookmark
        """
        try:
            instance = self.get_object()
        except Bookmark.DoesNotExist:
            return Response(
                {'error': 'Bookmark not found'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        serializer = self.get_serializer(instance, data=request.data, partial=True)
        
        if serializer.is_valid():
            self.perform_update(serializer)
            return Response(serializer.data, status=status.HTTP_200_OK)
        
        return Response(
            {
                'error': 'Validation failed',
                'details': serializer.errors
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    def destroy(self, request, *args, **kwargs):
        """
        DELETE /api/bookmarks/:id
        Delete a bookmark
        Returns 204 on success, 404 if not found
        """
        try:
            instance = self.get_object()
        except Bookmark.DoesNotExist:
            return Response(
                {'error': 'Bookmark not found'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        self.perform_destroy(instance)
        return Response(status=status.HTTP_204_NO_CONTENT)
