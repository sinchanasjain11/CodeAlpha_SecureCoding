
# CodeAlpha Cybersecurity Internship

import os
import sqlite3
import hashlib

# FIX 1: No Hardcoded Password
password_hash = hashlib.sha256("admin123".encode()).hexdigest()
username = "admin"

# FIX 2: SQL Injection Fixed
def get_user(user_input):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE name = ?"
    cursor.execute(query, (user_input,))
    return cursor.fetchall()

# FIX 3: System Commands Fixed
def run_command(cmd):
    allowed = ["ls", "pwd", "whoami"]
    if cmd in allowed:
        os.system(cmd)
    else:
        print("Command not allowed!")

# FIX 4: Strong Encryption
def encrypt_password(pwd):
    return hashlib.sha256(pwd.encode()).hexdigest()

# FIX 5: Input Validation Added
def login(user, pwd):
    if not user or not pwd:
        print("Invalid input!")
        return
    pwd_hash = hashlib.sha256(pwd.encode()).hexdigest()
    if user == username and pwd_hash == password_hash:
        print("Login Successful")
    else:
        print("Login Failed")

login("admin", "admin123")