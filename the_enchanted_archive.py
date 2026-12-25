
import streamlit as st
import sqlite3
from datetime import date, timedelta

# Connect to the library database
conn = sqlite3.connect("library.db")
cursor = conn.cursor()

# Create the Books table
cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    book_id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    author TEXT NOT NULL,
    genre TEXT,
    description TEXT,
    availability TEXT DEFAULT 'Available'
)
""")


# Create the Borrowing Records table
cursor.execute("""
CREATE TABLE IF NOT EXISTS borrowing_records (
    record_id INTEGER PRIMARY KEY AUTOINCREMENT,
    book_id INTEGER,
    borrower_name TEXT NOT NULL,
    borrow_date TEXT,
    due_date TEXT,
    return_date TEXT,
    status TEXT DEFAULT 'Borrowed',
    FOREIGN KEY (book_id) REFERENCES books(book_id)
)
""")

# Check whether due_date already exists
cursor.execute("PRAGMA table_info(borrowing_records)")
columns = [column[1] for column in cursor.fetchall()]

# Add due_date if it is missing
if "due_date" not in columns:
    cursor.execute(
        "ALTER TABLE borrowing_records ADD COLUMN due_date TEXT"
    )

conn.commit()
conn.close()


st.set_page_config(
    page_title="The Enchanted Archive",
    page_icon="🕯️",
    layout="wide"
)

# Custom website design
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Uncial+Antiqua&family=IM+Fell+English&family=EB+Garamond&display=swap');

@font-face {
      font-family: 'HarryPotter';
    src: url('./app/static/harryp.TTF') format('truetype');
    
}

.stApp {
    background:
        linear-gradient(
            rgba(10, 12, 10, 0.48),
            rgba(10, 12, 10, 0.68)
        ),
        url('./app/static/Poudlard.jpg');

    background-size: cover;
    background-position: center;
    background-attachment: fixed;
    background-repeat: no-repeat;
    color: #F3E6C8;
}


h1, h2, h3 {
    font-family: 'Uncial Antiqua', serif !important;
    color: #C49A50 !important;
}

*:not(span):not([data-testid="stIconMaterial"]) {
    font-family: 'HarryPotter', serif !important;
}

[data-testid="stSidebar"] button {
    background-color: #5B1724 !important;
    color: #F5E6C8 !important;
    border: 1px solid #9B7042 !important;
    border-radius: 8px !important;
    transition: 0.3s ease;
}

[data-testid="stSidebar"] button:hover {
    background-color: #7A2638 !important;
    border-color: #D4AF72 !important;
    color: #FFFFFF !important;
}

.welcome h1 {
    font-family: 'HarryPotter', serif !important;
    font-size: 55px;
    color: #C49A50 !important;
}

.welcome p {
    font-family: 'IM Fell English', serif;
    font-size: 21px;
    color: #E9DDBF;
}
.welcome-frame {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 28px;
    padding: 30px 20px;
    margin-bottom: 25px;
    background: linear-gradient(
        145deg,
        rgba(35, 20, 16, 0.88),
        rgba(15, 13, 12, 0.82)
    );
    border: 3px double #B18A43;
    border-radius: 12px;
    box-shadow:
        0 0 15px rgba(196, 154, 80, 0.25),
        inset 0 0 20px rgba(0, 0, 0, 0.6);
}

.welcome-frame h1 {
    margin: 0;
    text-align: center;
}

.floating-candle {
    font-size: 43px;
    animation: floatCandle 3s ease-in-out infinite;
    filter: drop-shadow(0 0 10px #F5B942);
}

.floating-candle.right {
    animation-delay: 1.5s;
}

@keyframes floatCandle {
    0%, 100% {
        transform: translateY(0px);
    }
    50% {
        transform: translateY(-13px);
    }
}


.book-card {
    background: linear-gradient(145deg, #38251F, #201A17);
    color: #E9DDBF;
    padding: 22px;
    border: 1px solid #B18A43;
    border-radius: 10px;
    min-height: 230px;
    box-shadow: 0 6px 18px rgba(0,0,0,0.5);
    transition: transform 0.3s ease;
}

.book-card h3 {
    color: #D6B46A !important;
    font-family: 'HarryPotter', serif !important;
    font-size: 23px;
}

.book-card p {
    color: #E9DDBF;
    font-size: 17px;
}

.book-genre {
    color: #C49A50;
    font-size: 14px;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.book-card:hover {
    transform: translateY(-5px);
    border-color: #E3C47B;
}

</style>
""", unsafe_allow_html=True)

st.sidebar.title("✦ The Archive ✦")
st.sidebar.markdown("### Explore the library")

if "page" not in st.session_state:
    st.session_state.page = "The Entrance"

if st.sidebar.button("⌂  The Entrance", use_container_width=True):
    st.session_state.page = "The Entrance"
    st.rerun()

if st.sidebar.button("📚  Book Catalogue", use_container_width=True):
    st.session_state.page = "Book Catalogue"
    st.rerun()

if st.sidebar.button("🔎  Find a Volume", use_container_width=True):
    st.session_state.page = "Find a Volume"
    st.rerun()

st.sidebar.markdown("---")
st.sidebar.markdown("### Librarian's Desk")

if st.sidebar.button("✒️  Add a Book", use_container_width=True):
    st.session_state.page = "Add a Book"
    st.rerun()

if st.sidebar.button("📖  Borrow a Book", use_container_width=True):
    st.session_state.page = "Borrow a Book"
    st.rerun()

if st.sidebar.button("↩️  Return a Book", use_container_width=True):
    st.session_state.page = "Return a Book"
    st.rerun()
if st.sidebar.button("📋  Borrowing Records", use_container_width=True):
    st.session_state.page = "Borrowing Records"
    st.rerun()

page = st.session_state.page

# Add a Book page
if page == "Add a Book":

    st.markdown("## ✒️ Add a New Volume")
    st.write("A new story is waiting to join our collection...")

    with st.form("add_book_form"):

        title = st.text_input("Book Title")
        author = st.text_input("Author")

        genre = st.selectbox(
            "Genre",
            ["Fantasy", "Adventure", "Gothic", "Mystery",
             "Romance", "History", "Science", "Other"]
        )

        description = st.text_area("Book Description")

        submitted = st.form_submit_button("✦ Add to the Archive")

        if submitted:
            if not title.strip() or not author.strip():
                st.error("Please enter the book title and author.")
            else:
                conn = sqlite3.connect("library.db")
                cursor = conn.cursor()

                cursor.execute("""
                    INSERT INTO books (title, author, genre, description)
                    VALUES (?, ?, ?, ?)
                """, (title, author, genre, description))

                conn.commit()
                conn.close()

                st.success(f"'{title}' has been added to the Archive!")
                st.session_state.page = "The Entrance"
                st.rerun()

    st.stop()

# Borrow a Book page
if page == "Borrow a Book":

    st.markdown("## 📖 Borrow a Volume")
    st.write("Choose a book and begin your next adventure.")

    conn = sqlite3.connect("library.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT book_id, title, author
        FROM books
        WHERE availability = 'Available'
    """)

    available_books = cursor.fetchall()
    conn.close()

    if available_books:

        with st.form("borrow_book_form"):

            borrower = st.text_input("Borrower's Name")

            selected_book = st.selectbox(
                "Choose a Book",
                available_books,
                format_func=lambda book: f"{book[1]} - {book[2]}"
            )

            borrow_date = date.today()
            due_date = borrow_date + timedelta(days=30)

            st.write(f"Borrowing Date: {borrow_date}")
            st.write(f"Return Deadline: {due_date}")

            st.info("You have 30 days to return this book.")

            submitted = st.form_submit_button("✦ Confirm Borrowing")

            if submitted:

                if not borrower.strip():
                    st.error("Please enter the borrower's name.")

                else:
                    conn = sqlite3.connect("library.db")
                    cursor = conn.cursor()

                    cursor.execute("""
                        UPDATE books
                        SET availability = 'Borrowed'
                        WHERE book_id = ?
                        AND availability = 'Available'
                    """, (selected_book[0],))

                    if cursor.rowcount == 1:

                        cursor.execute("""
                            INSERT INTO borrowing_records
                            (book_id, borrower_name, borrow_date,
                             due_date, status)
                            VALUES (?, ?, ?, ?, 'Borrowed')
                        """, (
                            selected_book[0],
                            borrower,
                            borrow_date.isoformat(),
                            due_date.isoformat()
                        ))

                        conn.commit()
                        conn.close()

                        st.success("Book successfully borrowed!")

                        st.session_state.page = "The Entrance"
                        st.rerun()

                    else:
                        conn.rollback()
                        conn.close()
                        st.error("This book is no longer available.")

    else:
        st.info("No books are currently available.")

    st.stop()

# Return a Book page
if page == "Return a Book":

    st.markdown("## ↩️ Return a Volume")
    st.write("Every adventure eventually brings a reader home.")

    conn = sqlite3.connect("library.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT borrowing_records.record_id,
               books.title,
               borrowing_records.borrower_name,
               borrowing_records.due_date
        FROM borrowing_records
        JOIN books
        ON borrowing_records.book_id = books.book_id
        WHERE borrowing_records.status = 'Borrowed'
    """)

    borrowed_books = cursor.fetchall()
    conn.close()

    if borrowed_books:

        with st.form("return_book_form"):

            selected_record = st.selectbox(
                "Select the book being returned",
                borrowed_books,
                format_func=lambda record:
                    f"{record[1]} — {record[2]}"
            )

            st.write(f"**Borrower:** {selected_record[2]}")
            st.write(f"**Due date:** {selected_record[3]}")

            submitted = st.form_submit_button("✦ Confirm Return")

            if submitted:

                conn = sqlite3.connect("library.db")
                cursor = conn.cursor()

                today = date.today().isoformat()

                cursor.execute("""
                    UPDATE borrowing_records
                    SET return_date = ?, status = 'Returned'
                    WHERE record_id = ?
                """, (today, selected_record[0]))

                cursor.execute("""
                    UPDATE books
                    SET availability = 'Available'
                    WHERE book_id = (
                        SELECT book_id
                        FROM borrowing_records
                        WHERE record_id = ?
                    )
                """, (selected_record[0],))

                conn.commit()
                conn.close()

                st.success(
                    f"'{selected_record[1]}' has been returned successfully!"
                )

                st.session_state.page = "The Entrance"
                st.rerun()

    else:
        st.info("There are no books currently waiting to be returned.")

    st.stop()
# Find a Volume page
if page == "Find a Volume":
    st.markdown("## 🔎 Find a Volume")
    st.write("Search the Archive and discover your next adventure.")

    conn = sqlite3.connect("library.db")
    cursor = conn.cursor()
    cursor.execute("""
        SELECT book_id, title, author, genre, description, availability
        FROM books
    """)
    books = cursor.fetchall()
    conn.close()    
    search = st.text_input(
        "🔎 Search by title or author",
        placeholder="Enter a title or author's name..."
    )

    genre = st.selectbox(
        "Choose a genre",
        ["All Genres", "Fantasy", "Adventure", "Gothic",
         "Mystery", "Romance", "History", "Science", "Other"]
    )

    status = st.selectbox(
        "Availability",
        ["All Books", "Available", "Borrowed"]
    )
    if st.button("🔎 Search the Archive"):
        results = []

        for book in books:
            book_id, title, author, book_genre, description, availability = book

            matches_search = (
                search.lower() in title.lower()
                or search.lower() in author.lower()
            )
            matches_genre = (
                genre == "All Genres" or book_genre == genre
            )
            matches_status = (
                status == "All Books" or availability == status
            )

            if matches_search and matches_genre and matches_status:
                results.append(book)

        if results:
            for book in results:
                book_id, title, author, book_genre, description, availability = book

                st.markdown(f"### 📖 {title}")
                st.write(f"**Author:** {author}")
                st.write(f"**Genre:** {book_genre}")
                st.write(f"**Description:** {description}")
                st.write(f"**Availability:** {availability}")
                st.markdown("---")
        else:
            st.warning("No matching books found in the Archive.")
    st.stop()
    # Borrowing Records page
if page == "Borrowing Records":
    st.markdown("## 📋 Borrowing Records")
    st.write("A record of every book borrowed from the Archive.")

    conn = sqlite3.connect("library.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT borrowing_records.record_id,
               books.title,
               borrowing_records.borrower_name,
               borrowing_records.borrow_date,
               borrowing_records.due_date,
               borrowing_records.return_date,
               borrowing_records.status
        FROM borrowing_records
        JOIN books
        ON borrowing_records.book_id = books.book_id
        ORDER BY borrowing_records.record_id DESC
    """)

    records = cursor.fetchall()
    conn.close()

    if records:
        for record in records:
            record_id, title, borrower, borrow_date, due_date, return_date, status = record

            st.markdown(f"### 📖 {title}")
            st.write(f"**Borrower:** {borrower}")
            st.write(f"**Borrowed on:** {borrow_date}")
            st.write(f"**Due date:** {due_date}")

            if return_date:
                st.write(f"**Returned on:** {return_date}")
                st.success("Returned")
            else:
                st.write("**Return date:** Not yet returned")

                if due_date and date.today().isoformat() > due_date:
                    st.error("Overdue!")
                else:
                    st.info("Currently borrowed")

            st.markdown("---")
    else:
        st.info("No borrowing records yet.")

    st.stop()
    # Book Catalogue page
if page == "Book Catalogue":
    st.markdown("## 📚 The Book Catalogue")
    st.write("Explore every volume currently held in the Archive.")

    conn = sqlite3.connect("library.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT book_id, title, author, genre, description, availability
        FROM books
    """)

    books = cursor.fetchall()
    conn.close()

    st.markdown("### ✦ The Shelves ✦")

    if books:
        for i in range(0, len(books), 3):
            cols = st.columns(3)

            for col, book in zip(cols, books[i:i+3]):
                book_id, title, author, book_genre, description, availability = book

                with col:
                    st.markdown(f"""
                    <div class="book-card">
                        <div style="font-size:35px;">📖</div>
                        <h3>{title}</h3>
                        <p><b>By:</b> {author}</p>
                        <div class="book-genre">{book_genre}</div>
                        <p>{description}</p>
                        <p><b>Status:</b> {availability}</p>
                    </div>
                    """, unsafe_allow_html=True)
    else:
        st.info("The Archive is currently empty.")

    st.stop()

# Homepage
st.markdown("""
<div class="welcome">
<div class="welcome-frame">
<div class="floating-candle">🕯️</div>
<h1>The Enchanted Archive</h1>
<div class="floating-candle right">🕯️</div>
</div>
<p>Where every book holds a little magic...</p>
<p>Welcome, dear reader. Your next adventure awaits.</p>
</div>
""", unsafe_allow_html=True)
st.markdown("## ✦ The Library Collection")

st.write("Browse the shelves and discover your next adventure.")

# Add sample books to the database if it is empty
conn = sqlite3.connect("library.db")
cursor = conn.cursor()

cursor.execute("SELECT COUNT(*) FROM books")
book_count = cursor.fetchone()[0]

if book_count == 0:
    sample_books = [
        ("The Philosopher's Stone", "J.K. Rowling", "Fantasy",
         "A young wizard discovers a world of magic."),
        ("The Secret Garden", "Frances Hodgson Burnett", "Adventure",
         "A mysterious garden hides a beautiful secret."),
        ("Dracula", "Bram Stoker", "Gothic",
         "A timeless tale of mystery and darkness."),
        ("The Hobbit", "J.R.R. Tolkien", "Fantasy",
         "An unexpected journey into a magical world."),
        ("Alice in Wonderland", "Lewis Carroll", "Adventure",
         "Follow Alice into a curious world."),
        ("Frankenstein", "Mary Shelley", "Gothic",
         "A haunting story of creation and ambition.")
    ]

    cursor.executemany("""
        INSERT INTO books (title, author, genre, description)
        VALUES (?, ?, ?, ?)
    """, sample_books)

    conn.commit()

# Retrieve books from the database
cursor.execute("""
    SELECT book_id, title, author, genre, description, availability
    FROM books
""")

books = cursor.fetchall()
conn.close()


# Search and genre filter
search_col, filter_col = st.columns([2, 1])

with search_col:
    search = st.text_input(
        "🔎 Search the shelves",
        placeholder="Enter a book title or author..."
    )

with filter_col:
    genre = st.selectbox(
        "Choose a genre",
        ["All Genres", "Fantasy", "Adventure", "Gothic"]
    )

# Filter books
filtered_books = []

for book in books:
    book_id, title, author, book_genre, description, availability = book

    matches_search = (
        search.lower() in title.lower()
        or search.lower() in author.lower()
    )

    matches_genre = (
        genre == "All Genres"
        or book_genre == genre
    )

    if matches_search and matches_genre:
        filtered_books.append(book)

# Display book cards
st.markdown("---")
st.markdown("## ✦ The Shelves ✦")

if filtered_books:
    for i in range(0, len(filtered_books), 3):
        cols = st.columns(3)

        for col, book in zip(cols, filtered_books[i:i+3]):
            book_id, title, author, book_genre, description, availability = book

            with col:
                st.markdown(f"""
                <div class="book-card">
                    <div style="font-size:35px;">📖</div>
                    <h3>{title}</h3>
                    <p><b>By:</b> {author}</p>
                    <div class="book-genre">{book_genre}</div>
                    <p>{description}</p>
                    <p><b>Status:</b> {availability}</p>
                </div>
                """, unsafe_allow_html=True)
else:
    st.warning("No books found in these shelves.")
