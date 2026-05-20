# Secure Coding Review 🔐

## About
A Secure Code Review project completed
during CodeAlpha Cybersecurity Internship.
This project identifies and fixes security
vulnerabilities in Python code.

## What Was Done
- Created vulnerable Python code
- Used Bandit tool to scan for vulnerabilities
- Found 3 security issues
- Fixed all vulnerabilities
- Documented all findings

## Vulnerabilities Found
1. Hardcoded Password
   Severity: Low
   Line: 8

2. SQL Injection
   Severity: Medium
   Line: 15

3. Unsafe System Commands
   Severity: High
   Line: 21

## How Vulnerabilities Were Fixed
1. Hardcoded Password
   Fix: Used SHA256 password hashing

2. SQL Injection
   Fix: Used parameterized queries

3. Unsafe System Commands
   Fix: Used command whitelisting

## Tools Used
- Python 3
- Bandit Security Scanner

## Files in This Repository
- vulnerable_code.py - Code with security issues
- secure_code.py - Fixed secure code
- findings_report.txt - Full findings report
- bandit_report.txt - Bandit scan results

## How to Run
Step 1: Install Python
Step 2: Install Bandit
        pip install bandit
Step 3: Run scan
        python -m bandit vulnerable_code.py

## Author
Sinchana S
CodeAlpha Cybersecurity Intern
2026
