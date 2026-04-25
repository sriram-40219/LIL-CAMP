class Item:
    def __init__(self, name, description, location, date, contact, category, status):
        self.name = name
        self.description = description
        self.location = location
        self.date = date
        self.contact = contact
        self.category = category
        self.status = status

    def to_dict(self):
        return {
            "name": self.name, "description": self.description, "location": self.location,
            "date": self.date, "contact": self.contact, "category": self.category, "status": self.status
        }