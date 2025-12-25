""" 
Password Manager CLI
A simple command-line password storage system with basic encryption.

Covers: Dictionaries, functions, loops, error handling, file I/O, input validation
Security Note: This uses basic XOR encryption for learning purposes only.
Real password managers use much stronger encryption (AES-256, etc.)
 """

import json
import os
import getpass
from datetime import datetime


# File where passwords are stored
VAULT_FILE = "password_vault.json"


def simple_encrypt(text, key): 
    ## NOTE it uses 'master_password' as 'key'
    """
    Simple XOR encryption for leaerning purposes
    In productin, use proper encryption libraries like cryptography.

    Args:
        text: String to encrypt
        key: Encryption key (string)

    Returns:
        Encrypted string in hexadecimal format
    """
    # Convert key bytes and reppeat to match text length
    key_bytes = (key * (len(text) // len(key) + 1))[:len(text)].encode()
    text_bytes = text.encode()

    # XOR each byte
    encrypted = bytes(t ^ k for t, k in zip(text_bytes, key_bytes))

    # Return as hexadecimal string
    return encrypted.hex()


def simple_decrypt(encrypted_hex, key):
    """
    Decrypt XOR-encrypted text.
    
    Args:
        encrypted_hex: Encrypted text in hexadecimal format
        key: Decryption key (string)
    
    Returns:
        Decrypted string
    """
    try:
        # Convert hex string back to bytes
        encrypted_bytes = bytes.fromhex(encrypted_hex)

        # Convert key to bytes and repeat to mach encrypted length
        key_bytes = (key * (len(encrypted_bytes) // len(key) + 1))[:len(encrypted_bytes)].encode()

        # XOR each byte
        decrypted = bytes(e ^ k for e, k in zip(encrypted_bytes, key_bytes))

        return decrypted.decode()
    
    except Exception as e:
        raise ValueError(f"Decryption failed: {e}")


def load_vault(master_password): 
    """
    Load the password vault from file.
    
    Args:
        master_password: Master password for decryption
    
    Returns:
        Dictionary containing all stored accounts
    """
    if not os.path.exists(VAULT_FILE):
        return
    
    try:
        # Read encrypted hex string
        with open(VAULT_FILE, 'r') as f:
            encrypted = f.read()
        
        # Decrypt to get JSON string
        decrypted_json = simple_decrypt(encrypted, master_password)

        # Parse JSON - this will fail if password is wrong
        vault = json.loads(decrypted_json) 
        # NOTE - if password is incorrect, it "decrypts" the hex string, but then fails to parse as valid JSON

        return vault

    except json.JSONDecodeError:
        print("[!] Wrong master password!")
        return None
    """ except Exception as e:
        print(f"[!] Error: {e}")
        return None """


def save_vault(vault, master_password): 
    """ 
    Save the password vault to file with encryption.
    
    Args:
        vault: Dictionary containing all accounts
        master_password: Master password for encryption 
    """
    try:
        # Convert vault to json string
        vault_json = json.dumps(vault)

        # Encrypt the ENTIRE JSON string
        encrypted = simple_encrypt(vault_json, master_password)

        # Save encrypted string to file
        with open(VAULT_FILE, 'w') as f:
            f.write(encrypted) # just the hex string
        
        return True
    
    except Exception as e:
        print(f"[x] Error saving vault: {e}")
        return False


def add_account(vault, master_password):
    """Add a new account to the vault"""
    print("\n" + "=" * 50)
    print("ADD NEW ACCOUNT")
    print("=" * 50)

    # Get account name, cannot be empty
    while True:
        account_name = input("\nAccount name (e.g. 'Google', 'Facebook', etc): ").strip()
        if account_name:
            break
        print("[!] Account name cannot be empty!")
    
    # Check if account already exists
    if account_name in vault:
        overwrite = input(f"[!] '{account_name}' already exists. Overwrite? (yes/no): ").lower()
        if overwrite != 'yes':
            print("[x] Cancelled.")
            return
    
    # Get username
    username = input("Username/Email: ").strip()

    # Get password (hidden input)
    while True:
        password =  getpass.getpass("Password: ")
        if password:
            password_confirm = getpass.getpass("Confirm password: ")
            if password == password_confirm:
                break
            else:
                print("[!] Passwords do not match! Try again.")
        else: 
            print("[!] Password cannot be empty")
    
    # Optional fields
    url = input("Website URL (optional): ").strip()
    notes = input("Notes (optional): ").strip()

    # Store account
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    vault[account_name] = {
        'username': username,
        'password': password,
        'url': url,
        'notes': notes,
        'created': now,
        'modified': now
    }
    save_vault(vault, master_password) 
    print(f"\n[o] Account '{account_name}' added successfully!")
    #print(vault[account_name])


def view_account(vault):
    """View details for a specific account"""
    if not vault:
        print("\n[!] Vault is empty! Add an account first.")
        return
    
    print("\n" + "=" * 50)
    print("VIEW ACCOUNT")
    print("=" * 50)

    # Show available accounts
    print("\nStored accounts")
    for i, account in enumerate(vault.keys(), 1): # NOTE interesting syntax
        print(f"    {i}. {account}")
    
    account_name = input("\nEnter account name: ").strip()

    if account_name not in vault:
        print(f"[x] Account ´{account_name}' not found!")
        return
    
    # Display account details
    account = vault[account_name]
    print("\n" + "-" * 50)
    print(f"Account: {account_name}")
    print("-" * 50)
    print(f"Username: {account['username']}")
    print(f"Password: {account['password']}")
    if account.get('url'):
        print(f"URL: {account['url']}")
    if account.get('notes'):
        print(f"Notes: {account['notes']}")
    print(f"Created at: {account.get('created', 'Unknown')}")
    print(f"Modified: {account.get('modified', 'Unknown')}")
    print("-" * 50)


def list_accounts(vault):
    """List all stored accounts"""
    if not(vault):
        print("\n[!] Vault is empty! Add an account first.")
        return
    
    print("\n" + "=" * 50)
    print(f"STORED ACCOUNTS ({len(vault)} total)")
    print("=" * 50)

    for account_name, data in vault.items():
        print(f"\n{account_name}")
        print(f"    Username: {data['username']}") # NOTE data is a dictinay, that's why we need data['username']
        if data.get('url'):
            print(f"    URL: {data['url']}")


def delete_account(vault, master_password):
    """Delete account from the vault"""
    if not vault:
        print("[!] Vault is empty, nothing to delete.")
        return
    
    print("\n" + "=" * 50)
    print("DELETE ACCOUNT")
    print("=" * 50)

    # Show available accounts
    print("\nStored accounts:")
    for i, account in enumerate(vault.keys(), 1):
        print(f"    {i}. {account}")
    
    account_name = input("\nEnter account name to delete: ").strip().lower()

    if account_name not in vault:
        print(f"[x] Account '{account_name}' not found!")
        return
    
    # Confirm deleteion
    confirm = input(f"[!] Are you sure you want to delete '{account_name}'? (yes/no): ").lower()
    if confirm == "yes":
        del vault[account_name]
        save_vault(vault, master_password)
        print(f"Account '{account_name}' deleted successfully.")
    else:
        print("[x] Cancelled.")


def search_account(vault):
    """Search for accounts by name"""
    if not vault:
        print("[!] Vault is empty! Nothing to search")
        return
    
    query = input("\nSearch for account: ").strip().lower()

    results = [account for account in vault.keys() if query in account.lower()]

    if results:
        print(f"\nFound \033[92m{len(results)}\033[0m results(s):")
        for account in results:
            print(f"    - {account}")
        else:
            print(f"[x] No accounts found matching '{query}'")

def show_help():
    """Display available commands"""
    print("\n" + "=" * 50)
    print("AVAILABLE COMMANDS")
    print("=" * 50)
    print("  add        - Add a new account")
    print("  view       - View account details")
    print("  list       - List all accounts")
    print("  search     - Search for accounts")
    print("  delete     - Delete an account")
    print("  help       - Show this help")
    print("  quit       - Exit password manager")
    print("=" * 50)


def main():
    """Main program loop"""
    print("\n" +  "=" * 50)
    print("PASSWORD MANAGAER CLI")
    print("=" * 50)
    print("\nSECURITY NOTE: This is for learning purposes only!")
    print("Use a real password manager for sensitive data")

    master_password = getpass.getpass("Enter master password: \n> ")

    if not master_password:
        print("[x] Master password cannot be empty")
        return

    ## TODO add master password param
    print("\nLoading vault...")
    vault = load_vault(master_password) 

    if vault is None:
        print("[x] Failed to unlock vault. Exiting")
        return
    
    if not vault:
        print("New vault created!")
    else:
        print(f"Vault unlocked! ({len(vault)} accounts loaded)")

    show_help()

    while True:
        try:
            command = input("\n > ").strip().lower()

            if not command:
                continue
            
            elif command == "quit" or command == "exit":
                print("Locking vault and exiting. Stay secure!")
                break

            elif command == "help":
                show_help()
            
            elif command == "add":
                add_account(vault, master_password)
            
            elif command == "view":
                view_account(vault)
            
            elif command == "list":
                list_accounts(vault)

            elif command == "delete":
                delete_account(vault, master_password)

            elif command == "search":
                search_account(vault)
            
            else:
                print(f"Unknown command: '{command}'. Type 'help' for available commands.")
        except KeyboardInterrupt:
            print("\n\n Interrupted. Locking vault and exiting.")
            break
        
        except Exception as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()