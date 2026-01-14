from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from django.utils import timezone
from datetime import timedelta
from .models import Book, Category, Author, Borrowing, UserProfile
from .forms import (
    UserRegistrationForm, BookForm, CategoryForm, 
    AuthorForm, BorrowingForm
)


def get_user_profile(user):
    """Helper function to get or create user profile"""
    profile, created = UserProfile.objects.get_or_create(user=user, defaults={'role': 'member'})
    return profile


def home(request):
    books = Book.objects.all()[:6]  # Show latest 6 books
    categories = Category.objects.all()
    return render(request, 'library_app/home.html', {
        'books': books,
        'categories': categories
    })


def register(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, 'Registration successful! You can now login.')
            return redirect('login')
    else:
        form = UserRegistrationForm()
    return render(request, 'library_app/register.html', {'form': form})


def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        from django.contrib.auth import authenticate
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password.')
    return render(request, 'library_app/login.html')


@login_required
def user_logout(request):
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('home')


def book_list(request):
    books = Book.objects.all()
    query = request.GET.get('q')
    category_filter = request.GET.get('category')
    author_filter = request.GET.get('author')

    if query:
        books = books.filter(
            Q(title__icontains=query) |
            Q(author__name__icontains=query) |
            Q(isbn__icontains=query) |
            Q(description__icontains=query)
        )

    if category_filter:
        books = books.filter(category_id=category_filter)

    if author_filter:
        books = books.filter(author_id=author_filter)

    categories = Category.objects.all()
    authors = Author.objects.all()

    return render(request, 'library_app/book_list.html', {
        'books': books,
        'categories': categories,
        'authors': authors,
        'query': query,
        'category_filter': category_filter,
        'author_filter': author_filter,
    })


def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    profile = get_user_profile(request.user)
    can_borrow = book.is_available() and profile.is_member()
    return render(request, 'library_app/book_detail.html', {
        'book': book,
        'can_borrow': can_borrow
    })


@login_required
def book_create(request):
    profile = get_user_profile(request.user)
    if not (profile.is_admin() or profile.is_librarian()):
        messages.error(request, 'You do not have permission to add books.')
        return redirect('book_list')

    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            book = form.save()
            messages.success(request, f'Book "{book.title}" added successfully!')
            return redirect('book_detail', pk=book.pk)
    else:
        form = BookForm()
    return render(request, 'library_app/book_form.html', {
        'form': form,
        'title': 'Add New Book'
    })


@login_required
def book_update(request, pk):
    profile = get_user_profile(request.user)
    if not (profile.is_admin() or profile.is_librarian()):
        messages.error(request, 'You do not have permission to edit books.')
        return redirect('book_list')

    book = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            book = form.save()
            messages.success(request, f'Book "{book.title}" updated successfully!')
            return redirect('book_detail', pk=book.pk)
    else:
        form = BookForm(instance=book)
    return render(request, 'library_app/book_form.html', {
        'form': form,
        'title': 'Edit Book',
        'book': book
    })


@login_required
def book_delete(request, pk):
    profile = get_user_profile(request.user)
    if not (profile.is_admin() or profile.is_librarian()):
        messages.error(request, 'You do not have permission to delete books.')
        return redirect('book_list')

    book = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        book.delete()
        messages.success(request, f'Book "{book.title}" deleted successfully!')
        return redirect('book_list')
    return render(request, 'library_app/book_confirm_delete.html', {'book': book})


@login_required
def category_list(request):
    profile = get_user_profile(request.user)
    if not (profile.is_admin() or profile.is_librarian()):
        messages.error(request, 'You do not have permission to view categories.')
        return redirect('home')

    categories = Category.objects.all()
    return render(request, 'library_app/category_list.html', {'categories': categories})


@login_required
def category_create(request):
    profile = get_user_profile(request.user)
    if not (profile.is_admin() or profile.is_librarian()):
        messages.error(request, 'You do not have permission to add categories.')
        return redirect('home')

    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            category = form.save()
            messages.success(request, f'Category "{category.name}" added successfully!')
            return redirect('category_list')
    else:
        form = CategoryForm()
    return render(request, 'library_app/category_form.html', {
        'form': form,
        'title': 'Add New Category'
    })


@login_required
def category_update(request, pk):
    profile = get_user_profile(request.user)
    if not (profile.is_admin() or profile.is_librarian()):
        messages.error(request, 'You do not have permission to edit categories.')
        return redirect('home')

    category = get_object_or_404(Category, pk=pk)
    if request.method == 'POST':
        form = CategoryForm(request.POST, instance=category)
        if form.is_valid():
            category = form.save()
            messages.success(request, f'Category "{category.name}" updated successfully!')
            return redirect('category_list')
    else:
        form = CategoryForm(instance=category)
    return render(request, 'library_app/category_form.html', {
        'form': form,
        'title': 'Edit Category',
        'category': category
    })


@login_required
def category_delete(request, pk):
    profile = get_user_profile(request.user)
    if not (profile.is_admin() or profile.is_librarian()):
        messages.error(request, 'You do not have permission to delete categories.')
        return redirect('home')

    category = get_object_or_404(Category, pk=pk)
    if request.method == 'POST':
        category.delete()
        messages.success(request, f'Category "{category.name}" deleted successfully!')
        return redirect('category_list')
    return render(request, 'library_app/category_confirm_delete.html', {'category': category})


@login_required
def author_list(request):
    profile = get_user_profile(request.user)
    if not (profile.is_admin() or profile.is_librarian()):
        messages.error(request, 'You do not have permission to view authors.')
        return redirect('home')

    authors = Author.objects.all()
    return render(request, 'library_app/author_list.html', {'authors': authors})


@login_required
def author_create(request):
    profile = get_user_profile(request.user)
    if not (profile.is_admin() or profile.is_librarian()):
        messages.error(request, 'You do not have permission to add authors.')
        return redirect('home')

    if request.method == 'POST':
        form = AuthorForm(request.POST)
        if form.is_valid():
            author = form.save()
            messages.success(request, f'Author "{author.name}" added successfully!')
            return redirect('author_list')
    else:
        form = AuthorForm()
    return render(request, 'library_app/author_form.html', {
        'form': form,
        'title': 'Add New Author'
    })


@login_required
def author_update(request, pk):
    profile = get_user_profile(request.user)
    if not (profile.is_admin() or profile.is_librarian()):
        messages.error(request, 'You do not have permission to edit authors.')
        return redirect('home')

    author = get_object_or_404(Author, pk=pk)
    if request.method == 'POST':
        form = AuthorForm(request.POST, instance=author)
        if form.is_valid():
            author = form.save()
            messages.success(request, f'Author "{author.name}" updated successfully!')
            return redirect('author_list')
    else:
        form = AuthorForm(instance=author)
    return render(request, 'library_app/author_form.html', {
        'form': form,
        'title': 'Edit Author',
        'author': author
    })


@login_required
def author_delete(request, pk):
    profile = get_user_profile(request.user)
    if not (profile.is_admin() or profile.is_librarian()):
        messages.error(request, 'You do not have permission to delete authors.')
        return redirect('home')

    author = get_object_or_404(Author, pk=pk)
    if request.method == 'POST':
        author.delete()
        messages.success(request, f'Author "{author.name}" deleted successfully!')
        return redirect('author_list')
    return render(request, 'library_app/author_confirm_delete.html', {'author': author})


@login_required
def borrow_book(request, pk):
    book = get_object_or_404(Book, pk=pk)
    profile = get_user_profile(request.user)
    
    if not profile.is_member():
        messages.error(request, 'Only members can borrow books.')
        return redirect('book_detail', pk=pk)

    if not book.is_available():
        messages.error(request, 'This book is not available for borrowing.')
        return redirect('book_detail', pk=pk)

    # Check if user already has this book borrowed
    existing_borrowing = Borrowing.objects.filter(
        book=book,
        borrower=request.user,
        status='borrowed'
    ).exists()

    if existing_borrowing:
        messages.error(request, 'You have already borrowed this book.')
        return redirect('book_detail', pk=pk)

    if request.method == 'POST':
        # Default borrowing period: 14 days
        due_date = timezone.now() + timedelta(days=14)
        borrowing = Borrowing.objects.create(
            book=book,
            borrower=request.user,
            due_date=due_date
        )
        book.available_copies -= 1
        book.save()
        messages.success(request, f'Book "{book.title}" borrowed successfully! Due date: {due_date.strftime("%Y-%m-%d")}')
        return redirect('my_borrowings')

    return render(request, 'library_app/borrow_confirm.html', {'book': book})


@login_required
def return_book(request, pk):
    borrowing = get_object_or_404(Borrowing, pk=pk)
    profile = get_user_profile(request.user)
    
    if borrowing.borrower != request.user and not (profile.is_admin() or profile.is_librarian()):
        messages.error(request, 'You do not have permission to return this book.')
        return redirect('my_borrowings')

    if borrowing.status == 'returned':
        messages.error(request, 'This book has already been returned.')
        return redirect('my_borrowings')

    if request.method == 'POST':
        borrowing.status = 'returned'
        borrowing.returned_date = timezone.now()
        borrowing.save()
        borrowing.book.available_copies += 1
        borrowing.book.save()
        messages.success(request, f'Book "{borrowing.book.title}" returned successfully!')
        return redirect('my_borrowings')

    return render(request, 'library_app/return_confirm.html', {'borrowing': borrowing})


@login_required
def my_borrowings(request):
    borrowings = Borrowing.objects.filter(borrower=request.user).order_by('-borrowed_date')
    return render(request, 'library_app/my_borrowings.html', {'borrowings': borrowings})


@login_required
def all_borrowings(request):
    profile = get_user_profile(request.user)
    if not (profile.is_admin() or profile.is_librarian()):
        messages.error(request, 'You do not have permission to view all borrowings.')
        return redirect('home')

    borrowings = Borrowing.objects.all().order_by('-borrowed_date')
    status_filter = request.GET.get('status')
    
    if status_filter:
        borrowings = borrowings.filter(status=status_filter)

    return render(request, 'library_app/all_borrowings.html', {
        'borrowings': borrowings,
        'status_filter': status_filter
    })

