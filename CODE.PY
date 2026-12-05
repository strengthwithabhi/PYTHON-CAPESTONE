# CAMPUS LOST & FOUND MANAGEMENT SYSTEM

import json

items = []
FILE_NAME = "lost_found.json"


# Function to save records
def save_data():
    try:
        with open(FILE_NAME, "w") as file:
            json.dump(items, file, indent=4)
    except Exception as e:
        print("Error saving data:", e)


# Function to load records
def load_data():
    global items

    try:
        with open(FILE_NAME, "r") as file:
            items = json.load(file)
        print("Previous records loaded successfully!")

    except FileNotFoundError:
        items = []
        print("No previous records found. Starting fresh.")

    except json.JSONDecodeError:
        items = []
        print("File is empty or damaged. Starting fresh.")


# Function to report a lost or found item
def report_item():

    print("\n--- REPORT AN ITEM ---")

    item_type = input("Enter type (Lost/Found): ").capitalize()

    if item_type not in ["Lost", "Found"]:
        print("Invalid item type.")
        return

    name = input("Enter item name: ")
    category = input("Enter category: ")
    location = input("Enter location: ")
    date = input("Enter date: ")
    description = input("Enter description: ")

    if not name.strip():
        print("Item name cannot be empty.")
        return

    if items:
        item_id = max(item["id"] for item in items) + 1
    else:
        item_id = 1

    record = {
        "id": item_id,
        "type": item_type,
        "name": name,
        "category": category,
        "location": location,
        "date": date,
        "description": description,
        "status": "Pending"
    }

    items.append(record)
    save_data()

    print("Item reported successfully!")
    print("Your Report ID is:", item_id)


# Function to display all items
def display_items():

    print("\n--- ALL REPORTED ITEMS ---")

    if len(items) == 0:
        print("No records available.")
        return

    for item in items:
        print("\nReport ID:", item["id"])
        print("Type:", item["type"])
        print("Name:", item["name"])
        print("Category:", item["category"])
        print("Location:", item["location"])
        print("Date:", item["date"])
        print("Description:", item["description"])
        print("Status:", item["status"])


# Function to search for an item
def search_item():

    keyword = input("Enter item name or category: ").lower()
    found = False

    for item in items:

        if (keyword in item["name"].lower()
                or keyword in item["category"].lower()):

            print("\nReport ID:", item["id"])
            print("Name:", item["name"])
            print("Type:", item["type"])
            print("Location:", item["location"])
            print("Status:", item["status"])

            found = True

    if not found:
        print("No matching item found.")


# Function to update item details
def update_item():

    try:
        item_id = int(input("Enter Report ID to update: "))

        for item in items:

            if item["id"] == item_id:

                print("1. Update Name")
                print("2. Update Location")
                print("3. Update Description")

                choice = input("Enter your choice: ")

                if choice == "1":
                    item["name"] = input("Enter new name: ")

                elif choice == "2":
                    item["location"] = input("Enter new location: ")

                elif choice == "3":
                    item["description"] = input("Enter new description: ")

                else:
                    print("Invalid choice.")
                    return

                save_data()
                print("Record updated successfully!")
                return

        print("Report ID not found.")

    except ValueError:
        print("Please enter a valid ID.")


# Function to mark an item as returned
def return_item():

    try:
        item_id = int(input("Enter Report ID: "))

        for item in items:

            if item["id"] == item_id:

                item["status"] = "Returned"
                save_data()

                print("Item marked as returned!")
                return

        print("Report ID not found.")

    except ValueError:
        print("Please enter a valid ID.")


# Function to delete a report
def delete_report():

    try:
        item_id = int(input("Enter Report ID to delete: "))

        for item in items:

            if item["id"] == item_id:

                items.remove(item)
                save_data()

                print("Report deleted successfully!")
                return

        print("Report ID not found.")

    except ValueError:
        print("Please enter a valid ID.")


# Function to display statistics
def show_statistics():

    total = len(items)
    lost = 0
    found = 0
    returned = 0
    pending = 0

    for item in items:

        if item["type"] == "Lost":
            lost += 1

        elif item["type"] == "Found":
            found += 1

        if item["status"] == "Returned":
            returned += 1

        else:
            pending += 1

    print("\n--- SYSTEM STATISTICS ---")
    print("Total Reports:", total)
    print("Lost Items:", lost)
    print("Found Items:", found)
    print("Returned Items:", returned)
    print("Pending Items:", pending)


# MAIN PROGRAM

load_data()

while True:

    print("\n===================================")
    print(" CAMPUS LOST & FOUND MANAGEMENT")
    print("===================================")

    print("1. Report Lost/Found Item")
    print("2. View All Reports")
    print("3. Search Item")
    print("4. Update Item Details")
    print("5. Mark Item as Returned")
    print("6. Delete Report")
    print("7. View Statistics")
    print("8. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        report_item()

    elif choice == "2":
        display_items()

    elif choice == "3":
        search_item()

    elif choice == "4":
        update_item()

    elif choice == "5":
        return_item()

    elif choice == "6":
        delete_report()

    elif choice == "7":
        show_statistics()

    elif choice == "8":
        print("Thank you for using Campus Lost & Found!")
        break

    else:
        print("Invalid choice! Please try again.")