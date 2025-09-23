# Member CRUD operations
import sqlite3

def connect_database():
    return sqlite3.connect("library.db") # name of the database

def create_member(name, membership_id, contact, membership_type):
    conn = connect_database()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO Members (Name, MembershipID, Contact, MembershipType)
        VALUES (?, ?, ?, ?)
                   """, (name, membership_id, contact, membership_type))
    conn.commit()
    conn.close()

def read_member():
    conn = connect_database()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Members")
    records = cursor.fetchall()
    conn.close()
    return records

def update_member(name, member_id, membership_id, contact, membership_type):
    conn = connect_database()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE Members
        SET Name = ?, MembershipID = ?, Contact = ?, MembershipType = ?
        WHERE MemberID = ?
    """, (name, membership_id, contact, membership_type, member_id))
    conn.commit()
    conn.close()

def delete_member(member_id):
    conn = connect_database()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM Members WHERE MemberID = ?", (member_id,))
    conn.commit()
    conn.close()