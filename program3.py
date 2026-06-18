# List of books (ID, Name)
books = [
    (101, "Harry Potter"),
    (102, "The Hobbit"),
    (103, "Pride and Prejudice"),
    (104, "The Alchemist"),
    (105, "Wings of Fire")
]

# Input book ID
search_id = int(input("Enter Book ID: "))

# Search for the book
for book in books:
    if book[0] == search_id:
        print(book[1])   # Print only book name
        break
else:
    print("Book not found")