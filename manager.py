import sqlite3
import getpass

# Name of the database file that will be created in your folder
DB_FILE = "vault.db"

def init_db():
    """Initializes the database and creates the table if it doesn't exist."""
    with sqlite3.connect(DB_FILE) as conn:
        cursor = conn.cursor()
        # Writing our first SQL command to create a table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS passwords (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                service TEXT NOT NULL,
                username TEXT NOT NULL,
                password TEXT NOT NULL
            )
        ''')
        conn.commit()

def add_credential():
    """Prompts the user and saves a new credential to the database."""
    service = input("Service Name (e.g., GitHub): ")
    username = input("Username/Email: ")
    # getpass hides the typing in the terminal for security
    password = getpass.getpass("Password (hidden): ")
    
    with sqlite3.connect(DB_FILE) as conn:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO passwords (service, username, password) VALUES (?, ?, ?)", 
                       (service, username, password))
        conn.commit()
    print(f"\n[+] Credentials for '{service}' saved successfully!")

def view_credentials():
    """Retrieves and displays all credentials from the database."""
    with sqlite3.connect(DB_FILE) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id, service, username, password FROM passwords")
        records = cursor.fetchall()
        
    if not records:
        print("\n[-] The vault is empty.")
        return
        
    print("\n" + "-"*50)
    print("🔐 STORED CREDENTIALS")
    print("-"*50)
    for row in records:
        print(f"ID: {row[0]} | Service: {row[1]} | User: {row[2]} | Pass: {row[3]}")
    print("-"*50)

def delete_credential():
    """Deletes a specific credential based on its ID."""
    record_id = input("Enter the ID of the credential to delete: ")
    
    with sqlite3.connect(DB_FILE) as conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM passwords WHERE id = ?", (record_id,))
        conn.commit()
        
        if cursor.rowcount > 0:
            print(f"\n[+] Credential ID {record_id} deleted.")
        else:
            print(f"\n[-] Credential ID {record_id} not found.")

def main():
    init_db()
    while True:
        print("\n" + "="*30)
        print("🛡️ LOCAL PASSWORD MANAGER")
        print("="*30)
        print("1. Add new credential")
        print("2. View all credentials")
        print("3. Delete a credential")
        print("4. Exit")
        
        choice = input("\nSelect an option (1-4): ")
        
        if choice == '1':
            add_credential()
        elif choice == '2':
            view_credentials()
        elif choice == '3':
            delete_credential()
        elif choice == '4':
            print("\nLocking vault. Goodbye!")
            break
        else:
            print("\n[-] Invalid option. Try again.")

if __name__ == "__main__":
    main()