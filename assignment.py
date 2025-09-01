class Smartphone:
    def __init__(self, brand, model, storage, battery_life):
        self.brand = brand
        self.model = model
        self.storage = storage  # in GB
        self.battery_life = battery_life  # in hours
        self._is_on = False  # Encapsulated attribute

    def power_on(self):
        if not self._is_on:
            self._is_on = True
            print(f"{self.brand} {self.model} is now ON.")
        else:
            print(f"{self.brand} {self.model} is already ON.")

    def power_off(self):
        if self._is_on:
            self._is_on = False
            print(f"{self.brand} {self.model} is now OFF.")
        else:
            print(f"{self.brand} {self.model} is already OFF.")

    def take_photo(self):
        if self._is_on:
            print(f"{self.brand} {self.model} takes a photo 📸.")
        else:
            print("Please turn on the phone first.")

    def __str__(self):
        return f"{self.brand} {self.model} with {self.storage}GB storage and {self.battery_life}h battery life"

#interface layer
class AndroidPhone(Smartphone):
    def take_photo(self):
        if self._is_on:
            print(f"{self.brand} {self.model} uses Google Camera to take a photo 🤖.")
        else:
            print("Android device is OFF. Please power it on.")

class iPhone(Smartphone):
    def take_photo(self):
        if self._is_on:
            print(f"{self.brand} {self.model} uses iOS Camera with Portrait Mode 🍎.")
        else:
            print("iPhone is OFF. Please power it on.")


#instantive and test

# Create instances
samsung = AndroidPhone("Samsung", "Galaxy S22", 128, 20)
iphone = iPhone("Apple", "iPhone 14", 256, 18)

# Display info
print(samsung)
print(iphone)

# Use methods
samsung.power_on()
samsung.take_photo()

iphone.power_on()
iphone.take_photo()
