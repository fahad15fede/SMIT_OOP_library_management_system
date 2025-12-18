from book import Book
from user import User
class Library():
    def __init__(self):
        self.book_shelf = []
        self.users = {}
    
    def add_book(self, book : Book):
        self.book_shelf.append(book)
    def search_by_title(self, title):
        for book in self.book_shelf:
            if book.is_available():
                if book.title == title:
                    return f'Book found : {book.title}'
        return 'Book not found.'
    
    def search_by_author(self, author):
        author_books = []
        for book in self.book_shelf:
            if book.is_available():
                if book.author == author:
                    author_books.append(book.title)
        if author_books:
            return f'Books by {author}: {author_books}'
        return 'No books found by this author.'
    
    def get_book_by_id(self, book_id):
        for book in self.book_shelf:
            if book.book_id == book_id:
                return book
        return None
    
    def borrow_book(self, user_id, name, book_id):
        user = self.users.get(user_id)
        if not user:
            user = User(user_id, name)
            self.users[user_id] = user
        book = self.get_book_by_id(book_id)
        if book and book.is_available():
            book.borrow_copy()
            user.borrow_book(book_id)
            return f"Book '{book.title}' borrowed successfully by {name} (ID: {user_id})."
        else:
            return "Book not available or not found."
    
    def return_book(self, user_id, book_id):
        user = self.users.get(user_id)
        if not user:
            return "User not found."
        book = self.get_book_by_id(book_id)
        if book and book_id in user.borrowed:
            book.return_copy()
            user.return_book(book_id)
            return f"Book '{book.title}' returned successfully by {user.name} (ID: {user_id})."
        else:
            return "Book not borrowed by this user or not found."
    
    def view_all_books(self):
        if not self.book_shelf:
            return "No books in the library."
        result = ""
        for book in self.book_shelf:
            result += book.get_details() + "\n\n"
        return result
    
    def update_copies(self, book_id, new_total_copies):
        book = self.get_book_by_id(book_id)
        if book:
            if new_total_copies > book.total_copies:
                added = new_total_copies - book.total_copies
                book.available_copies += added
            elif new_total_copies < book.total_copies:
                removed = book.total_copies - new_total_copies
                if book.available_copies >= removed:
                    book.available_copies -= removed
                else:
                    return "Cannot remove more copies than available."
            book.total_copies = new_total_copies
            return "Copies updated successfully."
        return "Book not found."
    
    def view_borrowed_books(self, user_id):
        user = self.users.get(user_id)
        if not user:
            return "User not found."
        if not user.borrowed:
            return "No books borrowed."
        borrowed_details = []
        for book_id in user.borrowed:
            book = self.get_book_by_id(book_id)
            if book:
                borrowed_details.append(f"ID: {book.book_id}, Title: {book.title}, Author: {book.author}")
        if borrowed_details:
            return f"Books borrowed by {user.name} (ID: {user_id}):\n" + "\n".join(borrowed_details)
        else:
            return "No valid borrowed books found."
