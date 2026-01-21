# Global variable to maintain total number of books
total_books = 0

# List to maintain multiple books
books = []

def add_book(book_id, title, author, available=True):
    """
    Add a new book to the system.
    Uses positional and keyword arguments.
    Default argument for availability status.
    """
    global total_books
    # Tuple for immutable book information (Book ID, Title)
    book_info = (book_id, title)
    # Dictionary for book records
    book = {
        'info': book_info,
        'author': author,
        'available': available
    }
    books.append(book)
    total_books += 1
    print(f"Book '{title}' added successfully.")

def display_books():
    """
    Display all available books.
    """
    if not books:
        print("No books in the library.")
        return
    from tabulate import tabulate
    table = []
    for book in books:
        table.append([
            book['info'][0],  # Book ID
            book['info'][1],  # Title
            book['author'],
            'Available' if book['available'] else 'Issued'
        ])
    print(tabulate(table, headers=['Book ID', 'Title', 'Author', 'Status'], tablefmt='grid'))

def issue_book(book_id):
    """
    Issue a book.
    """
    for book in books:
        if book['info'][0] == book_id:
            if book['available']:
                book['available'] = False
                print(f"Book '{book['info'][1]}' issued successfully.")
                return
            else:
                print(f"Book '{book['info'][1]}' is already issued.")
                return
    print(f"Book with ID {book_id} not found.")

def return_book(book_id):
    """
    Return a book.
    """
    for book in books:
        if book['info'][0] == book_id:
            if not book['available']:
                book['available'] = True
                print(f"Book '{book['info'][1]}' returned successfully.")
                return
            else:
                print(f"Book '{book['info'][1]}' is already available.")
                return
    print(f"Book with ID {book_id} not found.")

def get_total_books():
    """
    Show total number of books using global scope.
    """
    global total_books
    print(f"Total number of books: {total_books}")
