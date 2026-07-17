import sqlite3
from sqlite3 import Connection, Cursor
import hashlib

DB_NAME = "clinic.db"

def _hash(text):
    return hashlib.sha256(text.strip().encode()).hexdigest()

# Connection function
def get_connection() -> Connection:
    conn = sqlite3.connect(DB_NAME)
    return conn

# Create tables
def create_tables():
    conn = get_connection()
    cursor = conn.cursor()
    
    # Patients table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS patients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age TEXT,
            address TEXT,
            disease TEXT,
            medicines TEXT,
            visit_date TEXT
        )
    """)
    
    # Users table for login
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL,
            security_question TEXT NOT NULL,
            security_answer TEXT NOT NULL
        )
    """)

    # Add pin column if not exists (safe for existing databases)
    try:
        cursor.execute("ALTER TABLE users ADD COLUMN pin TEXT")
    except Exception:
        pass

    # Insert default admin if not exists
    cursor.execute("SELECT * FROM users WHERE username='admin'")
    if not cursor.fetchone():
        default_question = "What is your favorite color?"
        default_answer = "blue"
        cursor.execute("""
            INSERT INTO users (username, password, security_question, security_answer)
            VALUES (?, ?, ?, ?)
        """, ("admin", "admin", default_question, default_answer))
    
    conn.commit()
    conn.close()


# Update user password (normal)
def update_user_password(username, new_password):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE users SET password=? WHERE username=?", (new_password, username))
    conn.commit()
    conn.close()


# Reset password via security question
def reset_password_with_security(username, answer, new_password):
    """
    Returns True if password updated successfully, False if answer is wrong.
    """
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT security_answer FROM users WHERE username=?", (username,))
    row = cursor.fetchone()
    if row and row[0].strip().lower() == answer.strip().lower():
        cursor.execute("UPDATE users SET password=? WHERE username=?", (new_password, username))
        conn.commit()
        conn.close()
        return True
    conn.close()
    return False

# Get security question for username
def get_security_question(username):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT security_question FROM users WHERE username=?", (username,))
    row = cursor.fetchone()
    conn.close()
    return row[0] if row else None

# ── NEW: Update Security Question ─────────────────────────────────────────────
def update_security_question(username, current_password, new_question, new_answer):
    """Returns True if updated, False if current_password is wrong."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT password FROM users WHERE username=?", (username,))
    row = cursor.fetchone()
    if row and row[0] == current_password:
        cursor.execute(
            "UPDATE users SET security_question=?, security_answer=? WHERE username=?",
            (new_question, new_answer.strip().lower(), username)
        )
        conn.commit()
        conn.close()
        return True
    conn.close()
    return False

# ── NEW: PIN functions ────────────────────────────────────────────────────────
def has_pin(username):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT pin FROM users WHERE username=?", (username,))
    row = cursor.fetchone()
    conn.close()
    return bool(row and row[0])

def set_pin(username, current_password, pin):
    """Set or update PIN. Returns True on success, False if password wrong."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT password FROM users WHERE username=?", (username,))
    row = cursor.fetchone()
    if row and row[0] == current_password:
        cursor.execute("UPDATE users SET pin=? WHERE username=?", (_hash(pin), username))
        conn.commit()
        conn.close()
        return True
    conn.close()
    return False

def verify_pin(username, pin):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT pin FROM users WHERE username=?", (username,))
    row = cursor.fetchone()
    conn.close()
    if row and row[0]:
        return row[0] == _hash(pin)
    return False

def reset_password_with_pin(username, pin, new_password):
    """Reset password using PIN. Returns True on success."""
    if verify_pin(username, pin):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("UPDATE users SET password=? WHERE username=?", (new_password, username))
        conn.commit()
        conn.close()
        return True
    return False


# Patient CRUD operations
def add_patient(name, age, address, disease, medicines, visit_date):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO patients (name, age, address, disease, medicines, visit_date)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (name, age, address, disease, medicines, visit_date))
    conn.commit()
    conn.close()

def get_all_patients():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM patients ORDER BY id DESC")
    rows = cursor.fetchall()
    conn.close()
    return rows

def update_patient(id, name, age, address, disease, medicines, visit_date):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE patients
        SET name=?, age=?, address=?, disease=?, medicines=?, visit_date=?
        WHERE id=?
    """, (name, age, address, disease, medicines, visit_date, id))
    conn.commit()
    conn.close()

def delete_patient(id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM patients WHERE id=?", (id,))
    conn.commit()
    conn.close()

# Get patient by ID
def get_patient_by_id(patient_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM patients WHERE id=?", (patient_id,))
    patient = cursor.fetchone()
    conn.close()
    return patient

# User authentication
def check_user(username, password):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
    result = cursor.fetchone()
    conn.close()
    return result is not None