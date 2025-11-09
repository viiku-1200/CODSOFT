# task 5: contact Book


contacts = {}

def add_contact():
    """Adds a new contact to the book.""" [cite: 68]
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email: ")
    address = input("Enter address: ")
    
    if name in contacts:
        print("A contact with this name already exists.")
    else:
        contacts[name] = {
            "phone": phone,
            "email": email,
            "address": address
        }
        print(f"Contact '{name}' added successfully.")

def view_contacts():
    """Displays all saved contacts.""" [cite: 69]
    if not contacts:
        print("Your contact book is empty.")
    else:
        print("\n--- Your Contacts ---")
        for name, info in contacts.items():
            # Per instructions, display name and phone number in the list view
            print(f"Name: {name}, Phone: {info['phone']}")
        print("---------------------")

def search_contact():
    """Searches for a contact by name or phone number.""" [cite: 70]
    search_term = input("Enter name or phone number to search: ")
    found = False
    
    for name, info in contacts.items():
        if search_term == name or search_term == info['phone']:
            print(f"\n--- Contact Found ---")
            print(f"Name: {name}")
            print(f"Phone: {info['phone']}")
            print(f"Email: {info['email']}")
            print(f"Address: {info['address']}")
            print("---------------------")
            found = True
            break
            
    if not found:
        print("No contact found with that name or phone number.")

def update_contact():
    """Updates an existing contact's details.""" [cite: 71]
    name = input("Enter the name of the contact to update: ")
    if name in contacts:
        print(f"Updating contact: {name}. Leave blank to keep current value.")
        
        phone = input(f"New phone ({contacts[name]['phone']}): ")
        email = input(f"New email ({contacts[name]['email']}): ")
        address = input(f"New address ({contacts[name]['address']}): ")
        
        if phone:
            contacts[name]['phone'] = phone
        if email:
            contacts[name]['email'] = email
        if address:
            contacts[name]['address'] = address
            
        print(f"Contact '{name}' updated successfully.")
    else:
        print(f"Contact '{name}' not found.")

def delete_contact():
    """Deletes a contact from the book.""" [cite: 72]
    name = input("Enter the name of the contact to delete: ")
    if name in contacts:
        del contacts[name]
        print(f"Contact '{name}' deleted successfully.")
    else:
        print(f"Contact '{name}' not found.")

def main():
    """Main function to run the Contact Book interface."""
    while True:
        print("\n--- Contact Book Menu ---")
        print("1. Add Contact")
        print("2. View Contact List")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")
        
        choice = input("Enter your choice (1-6): ")
        
        if choice == '1':
            add_contact()
        elif choice == '2':
            view_contacts()
        elif choice == '3':
            search_contact()
        elif choice == '4':
            update_contact()
        elif choice == '5':
    
            delete_contact()
        elif choice == '6':
            print("Exiting Contact Book. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")

if __name__ == "__main__":
    main()