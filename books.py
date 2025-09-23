# Book CRUD operations
import sqlite3

def connect_database():
    return sqlite3.connect("library.db") # or the name created by member 5

def create_book(title, author, isbn, genre, availability):
    conn = connect_database()
    cursor = conn.cursor()
    cursor.execute(""" 
        INSERT INTO books (title, author, isbn, genre, availability)
        VALUES (?, ?, ?, ?, ?)    
    """, (title, author, isbn, genre, availability))
    conn.commit()
    conn.close()

def get_books():
    conn = connect_database()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM books")
    records = cursor.fetchall()
    conn.close()
    return records

def update_book(book_id, title, author, isbn, genre, availability):
    conn = connect_database()
    cursor = conn.cursor()
    cursor.execute("""
     UPDATE books 
     SET Title = ?, Author = ?, ISBN = ?, Genre = ?, Availability = ?
     WHERE book_id = ?   
    """ , (title, author, isbn, genre, availability, book_id))
    conn.commit()
    conn.close()

def delete_book(book_id):
    conn = connect_database()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM books WHERE book_id = ?", (book_id,))
    conn.commit()
    conn.close()