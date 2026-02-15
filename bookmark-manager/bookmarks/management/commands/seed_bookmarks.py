"""
Management command to seed the database with sample bookmarks
"""
from django.core.management.base import BaseCommand
from bookmarks.models import Bookmark


class Command(BaseCommand):
    help = 'Seeds the database with sample bookmarks'

    def handle(self, *args, **kwargs):
        # Check if bookmarks already exist
        if Bookmark.objects.exists():
            self.stdout.write(
                self.style.WARNING('Bookmarks already exist. Skipping seed.')
            )
            return

        # Seed data - at least 6 bookmarks
        seed_data = [
            {
                'url': 'https://github.com',
                'title': 'GitHub - Where the world builds software',
                'description': 'GitHub is where over 100 million developers shape the future of software, together. Contribute to the open source community.',
                'tags': ['development', 'git', 'collaboration']
            },
            {
                'url': 'https://stackoverflow.com',
                'title': 'Stack Overflow - Where Developers Learn & Share',
                'description': 'Stack Overflow is the largest online community for programmers to learn, share knowledge, and build careers.',
                'tags': ['development', 'community', 'programming']
            },
            {
                'url': 'https://developer.mozilla.org',
                'title': 'MDN Web Docs',
                'description': 'The MDN Web Docs site provides information about Open Web technologies including HTML, CSS, and APIs for both websites and progressive web apps.',
                'tags': ['documentation', 'web', 'reference']
            },
            {
                'url': 'https://www.python.org',
                'title': 'Welcome to Python.org',
                'description': 'The official home of the Python Programming Language. Find downloads, documentation, and community resources.',
                'tags': ['python', 'programming', 'documentation']
            },
            {
                'url': 'https://realpython.com',
                'title': 'Real Python - Python Tutorials',
                'description': 'Learn Python programming with tutorials, courses, and in-depth articles. From beginner to advanced topics.',
                'tags': ['python', 'tutorial', 'learning']
            },
            {
                'url': 'https://www.djangoproject.com',
                'title': 'Django - The Web framework for perfectionists with deadlines',
                'description': 'Django makes it easier to build better web apps more quickly and with less code. A high-level Python web framework.',
                'tags': ['python', 'django', 'web']
            }
        ]

        # Create bookmarks
        created_count = 0
        for data in seed_data:
            Bookmark.objects.create(**data)
            created_count += 1

        self.stdout.write(
            self.style.SUCCESS(f'Successfully created {created_count} bookmarks')
        )
