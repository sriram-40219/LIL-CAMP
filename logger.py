import json
import os
from datetime import datetime
from item import Item

LOST_FILE = "data/lost_items.json"
FOUND_FILE = "data/found_items.json"

class LostItemLogger:
    def __init__(self):
        os.makedirs("data", exist_ok=True)
        self.lost_items = self.load_items(LOST_FILE)
        self.found_items = self.load_items(FOUND_FILE)

    def load_items(self, filename):
        try:
            with open(filename, "r") as file:
                return json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def save_items(self, filename, items):
        with open(filename, "w") as file:
            json.dump(items, file, indent=4)

    def add_item(self, status):
        print(f"\nEnter {status} item details")
        name = input("Item Name: ").strip()
        desc = input("Description: ").strip()
        loc = input("Location: ").strip()
        date = input("Date (DD-MM-YYYY): ").strip()
        contact = input("Contact: ").strip()
        cat = input("Category: ").strip()

        item = Item(name, desc, loc, date, contact, cat, status)
        item_data = item.to_dict()

        if status == "Lost":
            self.lost_items.append(item_data)
            self.save_items(LOST_FILE, self.lost_items)
        else:
            self.found_items.append(item_data)
            self.save_items(FOUND_FILE, self.found_items)

        print(f"\n✅ {status} item saved into the data folder!")

    def show_menu(self):
        while True:
            print("\n===== LIL-CAMP SYSTEM =====")
            print("1. Add Lost Item\n2. Add Found Item\n3. Exit")
            try:
                choice = int(input("Enter choice: "))
                if choice == 1: self.add_item("Lost")
                elif choice == 2: self.add_item("Found")
                elif choice == 3: break
            except ValueError:
                print("Invalid input.")