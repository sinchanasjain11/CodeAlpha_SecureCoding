
# CodeAlpha Cybersecurity Internship

import os
import sqlite3

# VULNERABILITY 1: Hardcoded Password
password = "admin123"
username = "admin"

# VULNERABILITY 2: SQL Injection
def get_user(user_input):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE name = '" + user_input + "'"
    cursor.execute(query)
    return cursor.fetchall()

# VULNERABILITY 3: Running System Commands
def run_command(cmd):
    os.system(cmd)

# VULNERABILITY 4: Weak Encryption
def encrypt_password(pwd):
    return pwd[::-1]

# VULNERABILITY 5: No Input Validation
def login(user, pwd):
    if user == username and pwd == password:
        print("Login Successful")
    else:
        print("Login Failed")

login("admin", "admin123")