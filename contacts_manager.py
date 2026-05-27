import json
import re
from datetime import datetime
import csv
import os

def validate_phone(phone):
    digits = re.sub(r'\D', '', phone)
    if 10 <= len(digits) <= 15:
        return True, digits
    return False, None

def validate_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def add_contact(contacts):
    print("\n--- ADD NEW CONTACT ---")
    while True:
        name = input("Enter contact name: ").strip()
        if name:
            if name in contacts:
                print(f"⚠️ Contact '{name}' already exists!")
                choice = input("Do you want to update instead? (y/n): ").lower()
                if choice == 'y':
                    return update_contact(contacts, name)
                return contacts
            break
        print("❌ Name cannot be empty!")
    
    while True:
        phone = input("Enter phone number: ").strip()
        is_valid, cleaned_phone = validate_phone(phone)
        if is_valid:
            break
        print("❌ Invalid phone number! Please enter 10-15 digits.")
    
    while True:
        email = input("Enter email (optional, press Enter to skip): ").strip()
        if not email or validate_email(email):
            break
        print("❌ Invalid email format!")
    
    address = input("Enter address (optional): ").strip()
    group = input("Enter group (Friends/Work/Family/Other): ").strip().capitalize() or "Other"
    if group not in ["Friends", "Work", "Family", "Other"]:
        group = "Other"
    
    contacts[name] = {
        'phone': cleaned_phone,
        'email': email if email else None,
        'address': address if address else None,
        'group': group,
        'created_at': datetime.now().isoformat(),
        'updated_at': datetime.now().isoformat()
    }
    print(f"✅ Contact '{name}' added successfully!")
    save_to_file(contacts)
    return contacts

def search_contacts(contacts, search_term):
    search_term = search_term.lower().strip()
    return {name: info for name, info in contacts.items() if search_term in name.lower()}

def update_contact(contacts, target_name=None):
    print("\n--- UPDATE CONTACT ---")
    if not target_name:
        target_name = input("Enter the name of the contact to update: ").strip()
        
    if target_name not in contacts:
        print(f"❌ Contact '{target_name}' not found.")
        return contacts
    
    info = contacts[target_name]
    print(f"Updating '{target_name}'. Press Enter to keep current value.")
    
    while True:
        phone = input(f"Phone [{info['phone']}]: ").strip()
        if not phone:
            break
        is_valid, cleaned_phone = validate_phone(phone)
        if is_valid:
            info['phone'] = cleaned_phone
            break
        print("❌ Invalid phone format!")

    while True:
        email = input(f"Email [{info['email'] or 'None'}]: ").strip()
        if not email:
            break
        if validate_email(email):
            info['email'] = email
            break
        print("❌ Invalid email format!")

    address = input(f"Address [{info['address'] or 'None'}]: ").strip()
    if address:
        info['address'] = address
        
    group = input(f"Group (Friends/Work/Family/Other) [{info['group']}]: ").strip().capitalize()
    if group in ["Friends", "Work", "Family", "Other"]:
        info['group'] = group
        
    info['updated_at'] = datetime.now().isoformat()
    print(f"✅ Contact '{target_name}' updated successfully!")
    save_to_file(contacts)
    return contacts

def delete_contact(contacts):
    print("\n--- DELETE CONTACT ---")
    name = input("Enter the name of the contact to delete: ").strip()
    if name in contacts:
        if input(f"Are you sure you want to delete '{name}'? (y/n): ").lower() == 'y':
            del contacts[name]
            print(f"🗑️ Contact '{name}' deleted successfully.")
            save_to_file(contacts)
    else:
        print(f"❌ Contact '{name}' not found.")
    return contacts

def display_all(contacts):
    print(f"\n--- ALL CONTACTS ({len(contacts)} total) ---")
    if not contacts:
        print("Your address book is currently empty.")
        return
    print("=" * 60)
    for name, info in sorted(contacts.items()):
        print(f"👤 {name}\n   📞 Phone:   {info['phone']}\n   📧 Email:   {info['email'] or 'N/A'}\n   📍 Address: {info['address'] or 'N/A'}\n   👥 Group:   {info['group']}")
        print("-" * 40)

def display_search_results(results):
    if not results:
        print("❌ No matching contacts found.")
        return
    print(f"\nFound {len(results)} matching contact(s):\n" + "-" * 50)
    for i, (name, info) in enumerate(results.items(), 1):
        print(f"{i}. {name} | Group: {info['group']}\n   📞 Phone: {info['phone']} | 📧 Email: {info['email'] or 'N/A'}")
    print("-" * 50)

FILE_NAME = "contacts_data.json"

def save_to_file(contacts):
    try:
        with open(FILE_NAME, 'w') as f:
            json.dump(contacts, f, indent=4)
        print(f"💾 Contacts saved to {FILE_NAME}")
    except IOError as e:
        print(f"❌ Storage error saving file: {e}")

def load_from_file():
    if not os.path.exists(FILE_NAME):
        print("✅ No existing contacts file found. Starting fresh.")
        return {}
    try:
        with open(FILE_NAME, 'r') as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        print("⚠️ Warning: Data file corrupted. Loading empty state.")
        return {}

def export_to_csv(contacts):
    print("\n--- EXPORT TO CSV ---")
    if not contacts:
        print("❌ No contacts available to export.")
        return
    csv_file = "contacts_export.csv"
    try:
        with open(csv_file, mode='w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['Name', 'Phone', 'Email', 'Address', 'Group', 'Created At', 'Updated At'])
            for name, info in contacts.items():
                writer.writerow([name, info['phone'], info['email'] or '', info['address'] or '', info['group'], info['created_at'], info['updated_at']])
        print(f"📊 Success! System matrix exported to '{csv_file}'.")
    except IOError as e:
        print(f"❌ Failure writing file out to CSV: {e}")

def view_statistics(contacts):
    print("\n--- CONTACT STATISTICS ---")
    total = len(contacts)
    print(f"Total Contacts: {total}")
    if total == 0:
        return
    group_counts = {"Friends": 0, "Work": 0, "Family": 0, "Other": 0}
    for info in contacts.values():
        g = info.get('group', 'Other')
        group_counts[g] = group_counts.get(g, 0) + 1
    print("\nContacts by Group Distribution:")
    for group, count in group_counts.items():
        if count > 0:
            print(f"  🔹 {group}: {count} contact(s)")

def main():
    contacts = load_from_file()
    while True:
        print("\n" + "="*50 + "\n      CONTACT MANAGEMENT SYSTEM\n" + "="*50)
        print("1. Add New Contact\n2. Search Contact\n3. Update Contact\n4. Delete Contact\n5. View All Contacts\n6. Export to CSV\n7. View Statistics\n8. Exit\n" + "="*50)
        choice = input("Enter your choice (1-8): ").strip()
        if choice == '1':
            contacts = add_contact(contacts)
        elif choice == '2':
            matches = search_contacts(contacts, input("Enter name to search: "))
            display_search_results(matches)
        elif choice == '3':
            contacts = update_contact(contacts)
        elif choice == '4':
            contacts = delete_contact(contacts)
        elif choice == '5':
            display_all(contacts)
        elif choice == '6':
            export_to_csv(contacts)
        elif choice == '7':
            view_statistics(contacts)
        elif choice == '8':
            save_to_file(contacts)
            print("\n==================================================\nThank you for using Contact Management System!\n==================================================")
            break
        else:
            print("❌ Invalid input! Please enter a valid choice (1-8).")

if __name__ == "__main__":
    main()