import sqlite3
import subprocess
import shlex

# FIXED: Using Parameterized Queries to prevent SQL Injection
def get_user_profile_secure(username):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    
    # FIXED: The '?' acts as a placeholder; Python handles sanitization automatically
    query = "SELECT * FROM accounts WHERE username = ?"
    print(f"[Executing Secure Query]: {query} with parameter: {username}")
    
    cursor.execute(query, (username,))
    return cursor.fetchall()

# FIXED: Avoiding direct system shells to prevent Command Injection
def ping_host_secure(ip_address):
    print(f"[Running Secure System Command for IP]: {ip_address}")
    
    try:
        # FIXED: Pass arguments as a list and turn shell execution OFF
        # This treats any input characters (like &&) strictly as text data, not a command separator
        result = subprocess.run(["ping", "-n", "1", ip_address], capture_output=True, text=True, shell=False)
        print(result.stdout)
    except Exception as e:
        print(f"Error executing command: {e}")

if __name__ == "__main__":
    print("--- Testing Secure Functions ---")
    
    # Safe SQL execution
    get_user_profile_secure("admin' OR '1'='1")
    
    # Safe Command execution (The '&&' threat will now fail safely instead of executing malicious payloads)
    ping_host_secure("127.0.0.1 && whoami")