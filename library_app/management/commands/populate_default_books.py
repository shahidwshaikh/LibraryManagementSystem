from django.core.management.base import BaseCommand
from library_app.models import Category, Author, Book
from datetime import datetime


class Command(BaseCommand):
    help = 'Populate the database with default books'

    def handle(self, *args, **options):
        # Create Categories
        categories = {
            'Fiction': 'Fictional stories and novels',
            'Science Fiction': 'Science fiction and futuristic tales',
            'Mystery': 'Mystery and detective stories',
            'Biography': 'Life stories and memoirs',
            'Self-Help': 'Personal development and self-improvement',
            'History': 'Historical non-fiction',
            'Technology': 'Technology and computer science',
        }

        created_categories = {}
        for name, description in categories.items():
            category, created = Category.objects.get_or_create(
                name=name,
                defaults={'description': description}
            )
            created_categories[name] = category
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created category: {name}'))
            else:
                self.stdout.write(f'Category already exists: {name}')

        # Create Authors
        authors_data = [
            {'name': 'J.K. Rowling', 'bio': 'British author famous for the Harry Potter series'},
            {'name': 'George R.R. Martin', 'bio': 'Author of A Song of Ice and Fire'},
            {'name': 'Stephen King', 'bio': 'Master of horror and suspense fiction'},
            {'name': 'Agatha Christie', 'bio': 'Queen of mystery, detective fiction pioneer'},
            {'name': 'Isaac Asimov', 'bio': 'Pioneer of science fiction and futurism'},
            {'name': 'Steve Jobs', 'bio': 'Co-founder of Apple Inc.'},
            {'name': 'Malcolm Gladwell', 'bio': 'Popular non-fiction author and journalist'},
            {'name': 'Yuval Noah Harari', 'bio': 'Author of Sapiens and other historical works'},
        ]

        created_authors = {}
        for author_data in authors_data:
            author, created = Author.objects.get_or_create(
                name=author_data['name'],
                defaults={'bio': author_data['bio']}
            )
            created_authors[author_data['name']] = author
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created author: {author_data["name"]}'))
            else:
                self.stdout.write(f'Author already exists: {author_data["name"]}')

        # Create Books
        books_data = [
            {
                'title': 'Harry Potter and the Philosopher\'s Stone',
                'author': 'J.K. Rowling',
                'category': 'Fiction',
                'isbn': '9780747532699',
                'description': 'The first novel in the Harry Potter series',
                'total_copies': 5,
                'published_date': '1997-06-26'
            },
            {
                'title': 'Harry Potter and the Chamber of Secrets',
                'author': 'J.K. Rowling',
                'category': 'Fiction',
                'isbn': '9780747538494',
                'description': 'The second novel in the Harry Potter series',
                'total_copies': 5,
                'published_date': '1998-07-02'
            },
            {
                'title': 'A Game of Thrones',
                'author': 'George R.R. Martin',
                'category': 'Fantasy',
                'isbn': '9780553103540',
                'description': 'First book in A Song of Ice and Fire series',
                'total_copies': 4,
                'published_date': '1996-08-06'
            },
            {
                'title': 'The Shining',
                'author': 'Stephen King',
                'category': 'Mystery',
                'isbn': '9780385333312',
                'description': 'A terrifying tale of madness and isolation',
                'total_copies': 3,
                'published_date': '1977-05-23'
            },
            {
                'title': 'Murder on the Orient Express',
                'author': 'Agatha Christie',
                'category': 'Mystery',
                'isbn': '9780062073556',
                'description': 'A classic murder mystery novel',
                'total_copies': 4,
                'published_date': '1934-01-01'
            },
            {
                'title': 'Foundation',
                'author': 'Isaac Asimov',
                'category': 'Science Fiction',
                'isbn': '9780553293357',
                'description': 'A revolutionary science fiction epic',
                'total_copies': 3,
                'published_date': '1951-06-01'
            },
            {
                'title': 'Steve Jobs',
                'author': 'Steve Jobs',
                'category': 'Biography',
                'isbn': '9781451648539',
                'description': 'The exclusive biography of the Apple founder',
                'total_copies': 4,
                'published_date': '2011-10-24'
            },
            {
                'title': 'Outliers',
                'author': 'Malcolm Gladwell',
                'category': 'Self-Help',
                'isbn': '9780316017923',
                'description': 'The story of success',
                'total_copies': 3,
                'published_date': '2008-11-18'
            },
            {
                'title': 'Sapiens',
                'author': 'Yuval Noah Harari',
                'category': 'History',
                'isbn': '9780062316097',
                'description': 'A brief history of humankind',
                'total_copies': 5,
                'published_date': '2014-09-04'
            },
        ]

        for book_data in books_data:
            author = created_authors.get(book_data['author'])
            category_name = book_data['category']

            # Create category if it doesn't exist
            if category_name not in created_categories:
                category, _ = Category.objects.get_or_create(
                    name=category_name,
                    defaults={'description': f'{category_name} books'}
                )
                created_categories[category_name] = category
            else:
                category = created_categories[category_name]

            # Parse published_date into a date object if provided as string
            pub_date = book_data.get('published_date')
            if isinstance(pub_date, str) and pub_date:
                try:
                    pub_date = datetime.strptime(pub_date, '%Y-%m-%d').date()
                except Exception:
                    pub_date = None

            if author and category:
                defaults = {
                    'title': book_data['title'],
                    'author': author,
                    'category': category,
                    'description': book_data['description'],
                    'total_copies': book_data['total_copies'],
                    'available_copies': book_data['total_copies'],
                }
                if pub_date:
                    defaults['published_date'] = pub_date

                book, created = Book.objects.get_or_create(
                    isbn=book_data['isbn'],
                    defaults=defaults
                )
                if created:
                    self.stdout.write(self.style.SUCCESS(f'Created book: {book_data["title"]}'))
                else:
                    self.stdout.write(f'Book already exists: {book_data["title"]}')

        self.stdout.write(self.style.SUCCESS('Default books population completed!'))
