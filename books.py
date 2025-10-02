import tkinter as tk
from tkinter import ttk, messagebox
from db import create_tables, create_book, get_books, update_book, delete_book, sqlite3


def book_window():
    win = tk.Tk() # if you want to open from main gui change to tk.Toplevel()

    win.title("Book Management System")
    win.geometry("700x580")
    win.resizable(False, False)

    create_tables()

    # Header
    tk.Label(win, text="Book Management System", font=("Arial", 16, "bold")).grid(row=0, column=0, columnspan=2, pady=15, sticky="w")

# Input fields

    #Title
    tk.Label(win, text="Title").grid(row=1, column=0, padx=10, pady=5, sticky="e")
    title_entry = tk.Entry(win, width=25)
    title_entry.grid(row=1, column=1, padx=10, pady=5)

    #Author
    tk.Label(win, text="Author").grid(row=2, column=0, padx=10, pady=5, sticky="e")
    author_entry = tk.Entry(win, width=25)
    author_entry.grid(row=2, column=1, padx=10, pady=5)

    #ISBN
    tk.Label(win, text="ISBN").grid(row=3, column=0, padx=10, pady=5, sticky="e")
    isbn_entry = tk.Entry(win, width=25)
    isbn_entry.grid(row=3, column=1, padx=10, pady=10)

    #Genre
    tk.Label(win, text="Genre").grid(row=4, column=0, padx=10, pady=5, sticky="e")
    genre_entry = tk.Entry(win, width=25)
    genre_entry.grid(row=4, column=1, padx=10, pady=10)

    #Availablility
    tk.Label(win, text="Availability").grid(row=5, column=0, padx=10, pady=5, sticky="e")
    availability_entry = tk.Entry(win, width=25)
    availability_entry.grid(row=5, column=1, padx=10, pady=10)

    def clear_field():
        title_entry.delete(0, tk.END)
        author_entry.delete(0, tk.END)
        isbn_entry.delete(0, tk.END)
        genre_entry.delete(0, tk.END)
        availability_entry.delete(0, tk.END)

    def add_book():
        # Insert book into db.py and Treeview
        title = title_entry.get()
        author = author_entry.get()
        isbn = isbn_entry.get()
        genre = genre_entry.get()
        availability = availability_entry.get()

        if not title or not author or not isbn:
            messagebox.showerror("input Error", "Please fill in Title, Author and ISBN are required")
            return

        create_book(title, author, isbn, genre, availability) # Save in db.py
        book_tree.insert('', 'end', values=(title, author, isbn, genre, availability)) #This what show in UI
        clear_field()
        messagebox.showinfo("Successfully", f"Book'{title}' has been added!")

    def view_books():

        book_tree.delete(*book_tree.get_children()) #clear old row

        for book in get_books():
            #book[0] = ID, so skip it
            book_tree.insert("", "end", values=book[1:]) #This main purpose to skip id if db.py has it

    def delete_selected_book():
         # Delete selected book from db.py and Treeview
        selected_item = book_tree.selection()
        if not selected_item:
            messagebox.showerror("Select Book", "Please select a book to delete")
            return

        book_data = book_tree.item(selected_item, "values")
        isbn = book_data[2] # Assuming isbn is unique identifier

        #Asking before deleting data
        confirm = messagebox.askyesno("Delete Book", f"Are you sure you want to delete '{book_data[0]}'?")
        if confirm:
            delete_book(isbn) # call db.py delete
            book_tree.delete(selected_item) #Remove from Treeview
            messagebox.showinfo("Deleted", f"Book'{book_data[0]}' has been deleted")

    def update_selected_book():
        # Update selected book with current field values
        selected = book_tree.selection()
        if not selected:
            messagebox.showerror("Select Book", "Please select a book to update")
            return

        # This will pull the row data from treeview
        value = book_tree.item(selected[0])["values"]

        title, author, isbn, genre, availability = (
            title_entry.get(),
            author_entry.get(),
            isbn_entry.get(),
            genre_entry.get(),
            availability_entry.get()
        )

        conn = sqlite3
        cursor = conn.cursor()
        cursor.execute("SELECT book_id FROM books WHERE isbn = ?", (value[2],))
        row = cursor.fetchone()

        if not row:
            messagebox.showerror("Error", "Could not find book ID in database")
            return

        book_id = row[0]
        #Update DB record
        update_book(book_id, title, author, isbn, genre, availability)

        #Update treeview row
        book_tree.item(selected[0], values=(book_id, title, author, isbn, genre, availability))

        messagebox.showinfo("Updated", f"Book'{title}' has been updated")
        # Buttons

    button_frame = tk.Frame(win)
    button_frame.grid(row=6, column=0, columnspan=2, pady=15)

    tk.Button(button_frame, text ="Add Book", width=12, command=add_book).grid(row=0, column=0, pady=5)
    tk.Button(button_frame, text ="View Book", width=12, command=view_books).grid(row=0, column=1, pady=5)
    tk.Button(button_frame, text ="Update Book", width=12,command=update_selected_book ).grid(row=0, column=2, pady=5)
    tk.Button(button_frame, text ="Delete Book", width=12, command=delete_selected_book).grid(row=0, column=3, pady=5)

    # TreeView Table

    tree_frame = tk.Frame(win)
    tree_frame.grid(row=7, column=0, columnspan=2, pady=10)

    columns = ["Title", "Author", "ISBN", "Genre", "Availability"]
    book_tree = ttk.Treeview(tree_frame, columns=columns, show="headings", height=18)

    # define headings
    for col in columns:
        book_tree.heading(col, text=col)
        book_tree.column(col,width=120)

    book_tree.pack()

    win.mainloop()


if __name__ == "__main__":
    book_window()