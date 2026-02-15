"""
Frontend Views
Serves HTML templates for the bookmark manager frontend
"""
from django.shortcuts import render
from django.views.generic import TemplateView


class BookmarkListView(TemplateView):
    """
    Main view that serves the bookmark manager frontend
    """
    template_name = 'bookmarks/index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Bookmark Manager'
        return context
