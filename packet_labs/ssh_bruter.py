import time

# Defining our target environment settings
TARGET_USER = "admin"
CORRECT_PASSWORD = "cybersecurity"  # Hidden inside our wordlist

def attempt_login(username, password):
    """Simulates the backend server checking network credentials"""
    if username == TARGET_USER and password == CORRECT_PASSWORD:
        return True
    return False

print("[*] Starting automated credential audit...")
print(f"[*] Target User: '{TARGET_USER}'\n" + "-"*40)

# The logical core: Open the dictionary reference file
try:
    with open("passwords.txt", "r") as wordlist:
        for line in wordlist:
            # Clean the text line (remove trailing spaces/newlines)
            password = line.strip()
            
            print(f"[-] Testing password: {password}")
            time.sleep(0.3)  # Simulated network latency delay
            
            # Fire the authentication probe
            if attempt_login(TARGET_USER, password):
                print("-"*40)
                print(f"[+] SUCCESS! Valid Credentials Found.")
                print(f"[+] Username: {TARGET_USER}")
                print(f"[+] Password: {password}")
                break
        else:
            print("-"*40)
            print("[-] Audit Finished: No valid passwords found in wordlist.")
            
except FileNotFoundError:
    print("[!] Error: 'passwords.txt' file not found in current directory.")
