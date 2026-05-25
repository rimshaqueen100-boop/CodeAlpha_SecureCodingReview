import sqlite3
import os

# A flawed function that allows SQL Injection
def get_user_profile(username):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    
    # VULNERABILITY: Direct string formatting allows an attacker to break out of the query!
    query = f"SELECT * FROM accounts WHERE username = '{username}'"
    print(f"[Executing Query]: {query}")
    
    cursor.execute(query)
    return cursor.fetchall()

# A flawed function that allows Command Injection
def ping_host(ip_address):
    # VULNERABILITY: Directly passing user input to a system shell command
    print(f"[Running System Command]: ping {ip_address}")
    os.system(f"ping {ip_address}")

# Simulated User Input Tests
if __name__ == "__main__":
    print("--- Testing Vulnerable Functions ---")
    
    # Normal input works fine:
    # get_user_profile("admin")
    
    # Attack Input (SQL Injection):
    # If a user types: admin' OR '1'='1
    print("\n[!] Simulating SQL Injection attack input...")
    get_user_profile("admin' OR '1'='1")
    
    # Attack Input (Command Injection):
    # If a user types: 127.0.0.1 && whoami
    print("\n[!] Simulating Command Injection attack input...")
    ping_host("127.0.0.1 && whoami")