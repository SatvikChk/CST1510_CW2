import bcrypt
import sqlite3


def generate_hash(password):
    """Turn a password into a bcrypt hash (returned as text)."""
    byte_password = password.encode("utf-8")
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(byte_password, salt)
    return hashed.decode("utf-8")


def is_valid_hash(password, hashed):
    """True if the password matches the stored hash."""
    return bcrypt.checkpw(password.encode("utf-8"), hashed.encode("utf-8"))



def add_user(conn, username, password):
   curr = conn.cursor()
   curr.execute(
       "INSERT INTO users (username, password_hash) VALUES (?, ?)",
       (username, generate_hash(password))
   )
   conn.commit()

def register_user(conn, username, password):
    """Add a new user. Returns (True or False, a message)."""
    username = username.strip()
    if username == "" or "," in username:
        return False, "Username cannot be empty or contain a comma."
    if len(password) < 8:
        return False, "Password must be at least 8 characters."

    add_user(conn, username, password)
    return True, "Registered. You can log in now."

def get_user(conn, username):
    """Retrieve a user by username. Returns (username, password_hash) or None."""
    cursor = conn.cursor()
    cursor.execute("SELECT username, password_hash FROM users WHERE username = ?", (username,))
    return cursor.fetchone()

'''
def login_user(conn, username, password):
    """Check a username and password. Returns (True or False, a message)."""
    _, username, stored_hash = get_user(conn, username)
    if username.lower() == username.strip().lower():
        if is_valid_hash(password, stored_hash):
                    return True, "Welcome back!"
    return False, "Wrong username or password."

if __name__ == "__main__":
    conn = connect_db()
    _, msg = login_user(conn, "testyuser", "testypassword")
    print(msg)
'''


def login_user(conn, username, password):
    """Check a username and password. Returns (True or False, a message)."""

    user = get_user(conn, username)

    if user is None:
        return False, "Wrong username or password."

    username, stored_hash = user

    if username.lower() == username.strip().lower():
        if is_valid_hash(password, stored_hash):
            return True, "Welcome back!"

    return False, "Wrong username or password."
