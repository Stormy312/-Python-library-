# SQLite connection
import sqlite3

def create_tables():
    conn = sqlite3.connect("library.db")
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Books
        (
            book_id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            isbn TEXT UNIQUE NOT NULL,
            genre TEXT,
            availability TEXT
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Members (
            member_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            membership_id TEXT UNIQUE NOT NULL,
            contact TEXT,
            membership_type TEXT   
        )
    ''')

    conn.commit()
    conn.close()

def create_book(title, author, isbn, genre, availability):
    conn = sqlite3.connect("library.db")
    cursor = conn.cursor()
    cursor.execute('''
       INSERT INTO books (title, author, isbn, genre, availability) 
       VALUES (?, ?, ?, ?, ?)
           ''', (title, author, isbn, genre, availability))
    conn.commit()
    conn.close()

def get_books():
    conn = sqlite3.connect("library.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM books")
    records = cursor.fetchall()
    conn.close()
    return records

def update_book( book_id, title, author, isbn, genre, availability):
    conn = sqlite3.connect("library.db")
    cursor = conn.cursor()
    cursor.execute('''
    UPDATE books 
    SET TITLE = ?, AUTHOR = ?, ISBN = ?, GENRE = ?, AVAILABILITY = ?
        WHERE book_id = ?
                   ''', (title, author, isbn, genre, availability, book_id))
    conn.commit()
    conn.close()

def delete_book(book_id,):
    conn = sqlite3.connect("library.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM books WHERE BOOK_ID = ?", (book_id,))
    conn.commit()
    conn.close()

if __name__ == '__main__':
    create_tables()
    print("Tables created")
