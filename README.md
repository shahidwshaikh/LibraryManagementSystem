# Library Management System

A comprehensive web-based Library Management System built with Django that allows efficient management of books, users, and borrowing activities.

## Features

- **User Authentication**: Secure registration, login, and logout functionality
- **Role-Based Access Control**: Three user roles (Admin, Librarian, Member) with different permissions
- **Book Management**: Full CRUD operations for books (Create, Read, Update, Delete)
- **Category Management**: Organize books by categories
- **Author Management**: Manage author information
- **Book Borrowing**: Members can borrow books with automatic due date calculation
- **Book Returns**: Track and manage book returns with fine calculation for overdue books
- **Search & Filter**: Search books by title, author, ISBN, or filter by category and author
- **Responsive UI**: Modern, responsive interface built with Bootstrap 5
- **Secure Authentication**: Uses Django's built-in authentication system

## Technology Stack

- **Backend**: Django (Python)
- **Frontend**: HTML, CSS, Bootstrap 5
- **Database**: SQLite (default, can be configured for PostgreSQL)
- **Authentication**: Django Authentication System

## Installation

1. **Clone or download the project**

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**:
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

5. **Run migrations**:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Create a superuser** (optional, for admin access):
   ```bash
   python manage.py createsuperuser
   ```

7. **Run the development server**:
   ```bash
   python manage.py runserver
   ```

8. **Access the application**:
   - Open your browser and go to `http://127.0.0.1:8000/`
   - Admin panel: `http://127.0.0.1:8000/admin/`

## User Roles

### Admin
- Full access to all features
- Can manage books, categories, authors
- Can view all borrowings
- Can manage users

### Librarian
- Can add, edit, and delete books
- Can manage categories and authors
- Can view all borrowings
- Can mark books as returned

### Member
- Can view books
- Can borrow available books
- Can view and return their own borrowed books
- Cannot add or edit books

## Default User Setup

After running migrations, you can create users through:
1. Registration page (`/register/`)
2. Django admin panel (`/admin/`)
3. Command line: `python manage.py createsuperuser`

**Note**: When registering through the web interface, users are created as "Member" by default. To create Admin or Librarian users, use the Django admin panel or modify the user profile after registration.

## Project Structure

```
libraryManagementSystem/
├── library_project/          # Django project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── library_app/              # Main application
│   ├── models.py            # Database models
│   ├── views.py             # View functions
│   ├── forms.py             # Form definitions
│   ├── urls.py              # URL routing
│   └── admin.py             # Admin configuration
├── templates/                # HTML templates
│   ├── base.html
│   └── library_app/
├── static/                   # Static files (CSS, JS, images)
├── manage.py
├── requirements.txt
└── README.md
```

## Key Models

- **Book**: Stores book information (title, author, category, ISBN, copies, etc.)
- **Category**: Book categories
- **Author**: Author information
- **UserProfile**: Extended user profile with role information
- **Borrowing**: Tracks book borrowing transactions

## Usage

1. **Register/Login**: Create an account or login with existing credentials
2. **Browse Books**: View all available books with search and filter options
3. **Borrow Books**: Members can borrow available books (14-day borrowing period)
4. **Return Books**: Return borrowed books (fines calculated for overdue books)
5. **Manage Library**: Admins and Librarians can add/edit/delete books, categories, and authors

## Fine Calculation

- Books are due 14 days after borrowing
- Fine: $1.00 per day for overdue books
- Fine is automatically calculated when returning overdue books

## Database

The project uses SQLite by default. To use PostgreSQL:

1. Install PostgreSQL adapter: `pip install psycopg2-binary`
2. Update `DATABASES` in `settings.py`
3. Run migrations again

## Security Notes

- Change `SECRET_KEY` in `settings.py` before deploying to production
- Set `DEBUG = False` in production
- Configure `ALLOWED_HOSTS` for production deployment
- Use environment variables for sensitive settings

## Contributing

Feel free to fork this project and submit pull requests for any improvements.

## License

This project is open source and available for educational purposes.

## Support

For issues or questions, please check the Django documentation or create an issue in the project repository.

