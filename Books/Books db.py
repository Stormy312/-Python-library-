import sqlite3   # Book CRUD operations

def connect_database():
    return sqlite3.connect("library.db") # or the name created by member 5

def create_tables():
    conn = connect_database()
    cursor = conn.cursor()

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS books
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
      CREATE TABLE IF NOT EXISTS Members
      (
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
    conn = connect_database()
    cursor = conn.cursor()
    cursor.execute('''
       INSERT INTO books (title, author, isbn, genre, availability) 
       VALUES (?, ?, ?, ?, ?)
           ''', (title, author, isbn, genre, availability))
    conn.commit()
    conn.close()

def get_books():
    conn = connect_database()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM books")
    records = cursor.fetchall()
    conn.close()
    return records

def update_book(title, author, isbn, genre, availability):
    conn = connect_database()
    cursor = conn.cursor()
    cursor.execute('''
    UPDATE books 
    SET TITLE = ?, AUTHOR = ?, ISBN = ?, GENRE = ?, AVAILABILITY = ?
                   ''', (title, author, isbn, genre, availability))
    conn.commit()
    conn.close()

def delete_book(isbn):
    conn = connect_database()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM books WHERE ISBN = ?", (isbn,))
    conn.commit()
    conn.close()

if __name__ == '__main__':
    create_tables()
    print("Tables created")
