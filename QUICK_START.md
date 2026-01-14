# Quick Start Guide - Library Management System

## Prerequisites

Before running the project, make sure you have:
- **Python 3.8 or higher** installed
- **pip** (Python package installer) installed
- A terminal/command prompt

## Step-by-Step Instructions

### Step 1: Open Terminal/Command Prompt

- **Windows**: Press `Win + R`, type `cmd` or `powershell`, and press Enter
- **macOS/Linux**: Open Terminal

### Step 2: Navigate to Project Directory

```bash
cd C:\users\shahi\Desktop\libraryManagementSystem
```

### Step 3: Create Virtual Environment (Recommended)

Creating a virtual environment isolates project dependencies:

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate
```

After activation, you'll see `(venv)` in your terminal prompt.

### Step 4: Install Dependencies

Install all required packages:

```bash
pip install -r requirements.txt
```

This will install Django and other dependencies.

### Step 5: Run Database Migrations

Create the database tables:

```bash
# Create migration files (if needed)
python manage.py makemigrations

# Apply migrations to create database tables
python manage.py migrate
```

### Step 6: Create Superuser (Optional but Recommended)

Create an admin account to access the Django admin panel:

```bash
python manage.py createsuperuser
```

You'll be prompted to enter:
- Username
- Email address (optional)
- Password (twice for confirmation)

**Note**: After creating superuser, you can change their role to "Admin" in the Django admin panel.

### Step 7: Start the Development Server

Run the Django development server:

```bash
python manage.py runserver
```

You should see output like:
```
Starting development server at http://127.0.0.1:8000/
Quit the server with CTRL-BREAK.
```

### Step 8: Access the Application

Open your web browser and go to:

- **Home Page**: http://127.0.0.1:8000/
- **Admin Panel**: http://127.0.0.1:8000/admin/

## Using the Application

### For First-Time Users:

1. **Register a New Account**
   - Go to http://127.0.0.1:8000/register/
   - Fill in the registration form
   - Click "Register"
   - You'll be redirected to the login page

2. **Login**
   - Go to http://127.0.0.1:8000/login/
   - Enter your username and password
   - Click "Login"

3. **Browse Books**
   - Click "Books" in the navigation menu
   - Use search and filters to find books
   - Click "View Details" to see book information

4. **Borrow Books** (Members only)
   - View a book's details
   - Click "Borrow This Book" if available
   - Confirm the borrowing

5. **View Your Borrowings**
   - Click "My Borrowings" in the navigation
   - See all books you've borrowed
   - Return books when done

### For Administrators/Librarians:

1. **Change User Role** (via Admin Panel)
   - Login to http://127.0.0.1:8000/admin/
   - Go to "User Profiles"
   - Edit a user and change their role to "Admin" or "Librarian"

2. **Manage Books**
   - Click "Books" → "Add New Book"
   - Fill in book details
   - Save the book

3. **Manage Categories**
   - Click "Categories" in navigation
   - Add, edit, or delete categories

4. **Manage Authors**
   - Click "Authors" in navigation
   - Add, edit, or delete authors

5. **View All Borrowings**
   - Click "All Borrowings" in navigation
   - See all borrowing transactions
   - Filter by status

## Stopping the Server

To stop the development server:
- Press `Ctrl + C` in the terminal where the server is running
- Or close the terminal window

## Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'django'"
**Solution**: Make sure you've activated the virtual environment and installed dependencies:
```bash
venv\Scripts\activate  # Windows
pip install -r requirements.txt
```

### Issue: "Port 8000 is already in use"
**Solution**: Either stop the other process using port 8000, or run on a different port:
```bash
python manage.py runserver 8001
```

### Issue: "No such table: library_app_book"
**Solution**: Run migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

### Issue: "TemplateDoesNotExist"
**Solution**: Make sure you're in the correct directory and templates folder exists.

### Issue: Can't access admin panel
**Solution**: Create a superuser:
```bash
python manage.py createsuperuser
```

## Common Commands Reference

```bash
# Activate virtual environment (Windows)
venv\Scripts\activate

# Activate virtual environment (macOS/Linux)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Run server
python manage.py runserver

# Run server on specific port
python manage.py runserver 8001

# Check for errors
python manage.py check

# Access Django shell
python manage.py shell
```

## Next Steps

1. **Add Sample Data**: Use the admin panel or create books through the web interface
2. **Customize**: Modify templates, add features, or customize the design
3. **Deploy**: When ready, deploy to a production server (Heroku, AWS, etc.)

## Need Help?

- Check the main README.md for detailed documentation
- Review Django documentation: https://docs.djangoproject.com/
- Check for errors in the terminal output

