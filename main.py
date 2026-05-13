from contacts import *

FILENAME = "contacts.csv"

def menu():
    print("\n1. Add contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Remove Contact")
    print("5. Update Contact")
    print("6. Exit")


def main():
    contacts = load_contacts(FILENAME)

    while True:
        menu()
        choice = input("Choose: ")

        if choice == "1":
            add_contact(contacts)
        
        elif choice == "2":
            view_contacts(contacts)
        
        elif choice == "3":
            search_contact(contacts)

        elif choice == "4":
            remove_contact(contacts)

        elif choice == "5":
            update_contact(contacts)

        elif choice == "6":
            save_contacts(FILENAME, contacts)
            print("Saved. Goodbye!")
            break

        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()