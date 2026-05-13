import csv

def load_contacts(filename):
    contacts = []

    try:
        file = open(filename, "r")
        reader = csv.DictReader(file)
        for row in reader:
            contacts.append(dict(row))
        file.close()
    except FileExistsError:
        print("File not found, starting with empty contacts.")
    return contacts


def save_contacts(filename, contacts):
    with open(filename, "W", newline='') as file:
        fieldnames = ["firstName", "lastName", "phone", "email"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        
        writer.writeheader()
        for contact in contacts:
            writer.writerow(contact)
    


def add_contact(contacts):
    try:
        first = input("First name: ").capitalize()
        last = input("Lastname: ").capitalize()
        phone = input("Phone (xxx)xxx-xxx: ")
        email = input("email: ")

        if not phone.replace("(","").replace(")","").replace("_","").isdigit():
            raise ValueError("Invalid phone format")
        if "@" not in email or "." not in email:
            raise ValueError("Invalid email")
        
        contact = {
            "firstName": first,
            "lastName": last,
            "phone": phone,
            "email": email,
        }
        contacts.append(contact)
        print("Contacts added succesfully")
    except ValueError as e:
        print("Error:", e)

def view_contacts(contacts):
    if not contacts:
        print("No contacts found.")
        return
    
    print("\nFirst Name | Last Name | Phone | Email")
    print("-" * 50)
    for c in contacts:
        print(f"{c['firstName']} | {c['lastName']} | {c['phone']} | {c['email']}")


def search_contact(contacts):
    last = input("Enter last name to search: ").lower()
    found = False

    for c in contacts:
        if c['lastName'].lower() == last:
            print(f"{c['firstName']} | {c['lastName']} | {c['phone']} | {c['email']}")
            found = True

    if not found:
        print("Contact not found.")

def remove_contact(contacts):
    first = input("First name:").lower()
    last = input("Last name: ").lower()

    for c in contacts:
        if c['firstName'].lower() == first and c['lastName'].lower() == last:
            contacts.remove(c)
            print("Contact removed.")
            return
    print("Contact not found.")


def update_contact(contacts):
    last = input("Enter last name: ").lower()
    matches = [c for c in contacts if c['lastName'].lower() == last]

    if not matches:
        print("No contact found.")
        return
    
    for i, c in enumerate(matches):
        print(i + 1, c["firstName"], c["lastName"], c["phone"])
    
    

    try:
        choice = int(input("Choose contact number: ")) - 1
        new_phone = input("New phone: ")
        if not new_phone.replace("(","").replace(")", "").replace("-", "").isdigit():
            raise ValueError("Invalid phone")
        
        matches[choice]["phone"] = new_phone
        print("Updated successfully")
    
    except:
        print("Error updating contact.")