from datetime import datetime
menu={
                    "coffee": {
                                        "espresso": 2.5,
                                        "latte": 3.0,
                                        "cappuccino": 3.5
                    },
                    "tea": {
                                        "black": 2.0,
                                        "green": 2.5,
                                        "herbal": 3.0
                    }
                 }
snacks: {
                    "chips": 30.5,
                    "cookies": 20.0,
                    "cake": 300.0,
                    }
seating: {
                    "indoor": 200.0,
                    "outdoor": 100.0,
                    }
hours: {
                    "monday": "8am - 8pm",
                    "tuesday": "8am - 8pm",
                    "wednesday": "8am - 8pm",
                    "thursday": "8am - 8pm",
                    "friday": "8am - 10pm",
                    "saturday": "9am - 10pm",
                    "sunday": "9am - 8pm"
                    }
location:"Lucknow" 
contact: {
                    "phone": "9305885253",
                    "email": "sy354526@gmail.com"
                    
                    }
wifi: True
outlets: True
parking: {
                    "available": True,
                    "type": "street"
                    }
pet_friendly: False
payment_methods: {
                    "cash": True,
                    "credit_card": True,
                    "mobile_payment": True
                    }
ambiance: {
                    "music": "chill",
                    "lighting": "soft",
                    "decor": "modern"
                    }
class Cafe:
                    def __init__(self, name, menu, location, contact, ambiance, snacks, seating, hours, wifi, outlets, parking, pet_friendly, payment_methods):
                       self.name = name
                    self.menu = menu
                    self.location = location
                    self.contact = contact
                    self.ambiance = ambiance
                    self.snacks = snacks
                    self.seating = seating
                    self.hours = hours
                    self.wifi = wifi
                    self.outlets = outlets
                    self.parking = parking
                    self.pet_friendly = pet_friendly
                    self.payment_methods = payment_methods
                    def display_info(self):
                                        print(f"Cafe Name: {self.name}")
                                        print("Menu:")
                                        for category, items in self.menu.items():
                                            print(f"  {category.capitalize()}:")
                                        for item, price in items.items():
                                            print(f"    {item.capitalize()}: ${price:.2f}")
                                        print("Snacks:")
                                        for snack, price in self.snacks.items():
                                            print(f"  {snack.capitalize()}: ${price:.2f}")
                                        print(f"Location: {self.location}")
                                        print("Contact Information:")
                                        print(f"  Phone: {self.contact['phone']}")
                                        print(f"  Email: {self.contact['email']}")
                                        print("Ambiance:")
                                        for key, value in self.ambiance.items():
                                            print(f"  {key.capitalize()}: {value}")
                                        def is_open(self, day, time):
                                            if day in self.hours:
                                                open_time, close_time = self.hours[day].split(" - ")
                                        open_time = datetime.strptime(open_time, "%I%p")
                                        close_time = datetime.strptime(close_time, "%I%p")
                                        return open_time <= time <= close_time
                                        return False
from datetime import datetime
def order(self, item):
                                        for category, items in self.menu.items():
                                            if item in items:
                                                return f"Order placed for {item} at ${items[item]:.2f}"
                                        return "Item not found on the menu"
def snack_order(self, snack):
                                        if snack in self.snacks:
                                         return f"Snack order placed for {snack} at ${self.snacks[snack]:.2f}"
                                        return "Snack not found on the menu"
def contact_cafe(self):
                                        print("Contacting cafe...")
                                        print(f"Phone: {self.contact['phone']}")
                                        print(f"Email: {self.contact['email']}")
                                        
def check_wifi(self):
                                        if self.wifi:
                                         return "WiFi is available."
                                        return "No WiFi available."
def check_outlets(self):
                                        if self.outlets:
                                         return "Power outlets are available."
                                        return "No power outlets available."
def check_parking(self):
                                        if self.parking['available']:
                                         return f"Parking is available ({self.parking['type']})."
                                        return "No parking available."
def is_pet_friendly(self):
                                        if self.pet_friendly:
                                         return "Pets are allowed."
                                        return "No pets allowed."
def payment_options(self):
                                        return self.payment_methods
def ambiance_info(self):
                                        return self.ambiance
                    
cafe = Cafe(
    name="Cafe",
    menu=menu,
    location="Lucknow",
    contact={
        "phone": "9305885253",
        "email": "sy354526@gmail.com"
    },
    ambiance={
        "music": "Lo-fi beats",
        "lighting": "Soft and warm",
        "decor": "Modern and cozy"
    }
)
cafe.display_info()
from datetime import datetime
if __name__ == "__main__":
    # Example usage
    cafe.display_info()
    
    # Check if the cafe is open on a specific day and time
    day = "monday"
    time = datetime.strptime("10am", "%I%p")
    print(f"Is the cafe open on {day} at {time.strftime('%I:%M %p')}? {cafe.is_open(day, time)}")
    
    # Place an order for coffee
    print(cafe.order("latte"))
    
    # Place a snack order
    print(cafe.snack_order("cookies"))
    
    # Contact the cafe
    cafe.contact_cafe()
    
    # Check WiFi availability
    print(cafe.check_wifi())
    
    # Check power outlets availability
    print(cafe.check_outlets())
    
    # Check parking availability
    print(cafe.check_parking())
    
    # Check if the cafe is pet friendly
    print(cafe.is_pet_friendly())
    
    # Display payment options
    print("Payment options:", cafe.payment_options())
    
    print("Ambiance:", cafe.ambiance_info())
    
    
    