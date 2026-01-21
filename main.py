from library.library_utils import add_book, display_books, issue_book, return_book, get_total_books

def main():
    print("Welcome to the Library Management Utility System")

    # Add some books
    add_book(1, "Python Programming", "John Doe")
    add_book(2, "Data Structures", "Jane Smith", available=False)
    add_book(3, "Algorithms", "Bob Johnson")

    # Display all books
    print("\nAll books:")
    display_books()

    # Issue a book
    print("\nIssuing book with ID 1:")
    issue_book(1)

    # Display after issuing
    print("\nBooks after issuing:")
    display_books()

    # Return a book
    print("\nReturning book with ID 1:")
    return_book(1)

    # Display after returning
    print("\nBooks after returning:")
    display_books()

    # Show total books
    print("\nTotal books:")
    get_total_books()

if __name__ == "__main__":
    main()
