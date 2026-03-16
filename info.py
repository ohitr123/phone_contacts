import csv
import os

FILENAME = "contacts.csv"


def load_contacts(filename=FILENAME):
    """Load contacts from CSV into a dictionary {name: phone}."""
    contacts = {}
    if os.path.exists(filename):
        with open(filename, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                name = row.get("name", "").strip()
                phone = row.get("phone", "").strip()
                if name:
                    contacts[name] = phone
    return contacts


def save_contacts(contacts, filename=FILENAME):
    """Save contacts dictionary back to CSV."""
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["name", "phone"])
        writer.writeheader()
        for name, phone in sorted(contacts.items()):
            writer.writerow({"name": name, "phone": phone})
    print(f"  ✔  Contacts saved to '{filename}'.")


def add_contact(contacts):
    """Prompt user for a new contact and add it."""
    name = input("  Enter name  : ").strip()
    if not name:
        print("  ✘  Name cannot be empty.")
        return
    phone = input("  Enter phone : ").strip()
    if not phone:
        print("  ✘  Phone cannot be empty.")
        return
    if name in contacts:
        overwrite = input(f"  '{name}' already exists ({contacts[name]}). Overwrite? (y/n): ").strip().lower()
        if overwrite != "y":
            print("  –  Add cancelled.")
            return
    contacts[name] = phone
    save_contacts(contacts)
    print(f"  ✔  Added: {name} → {phone}")


def delete_contact(contacts):
    """Prompt user for a name and remove it."""
    name = input("  Enter name to delete: ").strip()
    if name in contacts:
        confirm = input(f"  Delete '{name}' ({contacts[name]})? (y/n): ").strip().lower()
        if confirm == "y":
            del contacts[name]
            save_contacts(contacts)
            print(f"  ✔  Deleted: {name}")
        else:
            print("  –  Delete cancelled.")
    else:
        print(f"  ✘  Contact '{name}' not found.")


def view_contacts(contacts):
    """Display all contacts in a formatted table."""
    if not contacts:
        print("  (no contacts yet)")
        return
    print(f"\n  {'NAME':<25} {'PHONE':<20}")
    print("  " + "-" * 45)
    for name in sorted(contacts):
        print(f"  {name:<25} {contacts[name]:<20}")
    print()


def search_contact(contacts):
    """Search for a contact by partial name match."""
    query = input("  Search name: ").strip().lower()
    results = {n: p for n, p in contacts.items() if query in n.lower()}
    if results:
        print(f"\n  Found {len(results)} result(s):")
        view_contacts(results)
    else:
        print(f"  ✘  No contacts matching '{query}'.")


def main():
    print("=" * 50)
    print("         📒  CONTACT MANAGER")
    print("=" * 50)

    contacts = load_contacts()
    print(f"  Loaded {len(contacts)} contact(s) from '{FILENAME}'.\n")

    menu = {
        "1": ("View all contacts",   lambda: view_contacts(contacts)),
        "2": ("Add contact",         lambda: add_contact(contacts)),
        "3": ("Delete contact",      lambda: delete_contact(contacts)),
        "4": ("Search contact",      lambda: search_contact(contacts)),
        "5": ("Quit",                None),
    }

    while True:
        print("\n  ── MENU ──────────────────────────")
        for key, (label, _) in menu.items():
            print(f"  {key}. {label}")
        print("  ──────────────────────────────────")

        choice = input("  Choice: ").strip()
        if choice not in menu:
            print("  ✘  Invalid option, try again.")
            continue

        label, action = menu[choice]
        if action is None:
            print("  Goodbye! 👋")
            break

        print(f"\n  ── {label.upper()} ──")
        action()


if __name__ == "__main__":
    main()