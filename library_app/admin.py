from django.contrib import admin
from .models import Category, Author, Book, Borrowing, UserProfile


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'description']
    search_fields = ['name']


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ['name', 'bio']
    search_fields = ['name']


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'category', 'isbn', 'available_copies', 'total_copies']
    list_filter = ['category', 'author']
    search_fields = ['title', 'isbn', 'author__name']


@admin.register(Borrowing)
class BorrowingAdmin(admin.ModelAdmin):
    list_display = ['book', 'borrower', 'borrowed_date', 'due_date', 'returned_date', 'status']
    list_filter = ['status', 'borrowed_date']
    search_fields = ['book__title', 'borrower__username']


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'role', 'phone_number']
    list_filter = ['role']
    search_fields = ['user__username', 'user__email']

