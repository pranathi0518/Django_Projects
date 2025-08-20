from collections import Counter, defaultdict, deque, namedtuple, OrderedDict

def add_book(books, new_arrivals, book_id, title, author, copies):
    Book = namedtuple('Book', ['book_id', 'title', 'author'])
    book_details = Book(book_id, title, author)
    new_arrivals[book_id] = book_details  
    books[book_id] += copies  

def issue_book(books, borrowing_history, borrowed_count, user_id, book_id, vip_requests=None):
    if books[book_id] > 0:  
        books[book_id] -= 1  
        borrowed_count[book_id] += 1  
        borrowing_history[user_id].appendleft(book_id)  
    elif vip_requests is not None:  
        vip_requests.append(book_id)
    else:
        print(f"Book {book_id} is not available.")

def return_book(books, book_id):
    books[book_id] += 1 
    
def get_top_borrowed_books(borrowed_count):
    return borrowed_count.most_common(2)

def get_borrowing_history(borrowing_history, user_id):
    return list(borrowing_history[user_id])

def display_new_arrivals(new_arrivals):
    return list(new_arrivals.values())


books = Counter()  
borrowing_history = defaultdict(deque)  
new_arrivals = OrderedDict()  
vip_requests = deque() 
borrowed_count = Counter()

add_book(books, new_arrivals, "B1", "The Great Gatsby", "F. Scott Fitzgerald", 5)
add_book(books, new_arrivals, "B2", "1984", "George Orwell", 3)
add_book(books, new_arrivals, "B3", "To Kill a Mockingbird", "Harper Lee", 2)

issue_book(books, borrowing_history, borrowed_count, "U1", "B1")
issue_book(books, borrowing_history, borrowed_count, "U1", "B2")
issue_book(books, borrowing_history, borrowed_count, "U1", "B3")
issue_book(books, borrowing_history, borrowed_count, "U2", "B1")
print(books, "B1")

issue_book(books, borrowing_history, borrowed_count, "VIP1", "B1", vip_requests)

print("Top 2 most borrowed books:", get_top_borrowed_books(borrowed_count))
print("Borrowing history for user U1:", get_borrowing_history(borrowing_history, "U1"))
print("New arrivals:", display_new_arrivals(new_arrivals))