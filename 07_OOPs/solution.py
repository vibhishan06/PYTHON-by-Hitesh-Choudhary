# Object-Oriented Programming (OOP) in Python

#1.
# class Car:                                          # A class (here, Car) is like a blueprint for creating objects. It bundles data(attributes) and functions that work on that data(methods) into one unit.
#     def __init__(self, brand, model):                  # The __init__ method is a special method called a constructor. It initializes the object's attributes when an object of the class is created.
#         self.brand = brand                              # 'self' refers to the current instance of the class. It allows access to the attributes and methods of the class in Python.
#         self.model = model

# myCar = Car("Toyota", "Corolla")
# print(myCar.brand)  # Output: Toyota
# print(myCar.model) # Output: Corolla


# my_new_car = Car("Tata", "Safari")
# print(my_new_car.brand)  # Output: Tata
# print(my_new_car.model) # Output: Safari


#2.
# class Car:                                          # A class (here, Car) is like a blueprint for creating objects. It bundles data(attributes) and functions that work on that data(methods) into one unit.
#     def __init__(self, brand, model):                  # The __init__ method is a special method called a constructor. It initializes the object's attributes when an object of the class is created.
#         self.brand = brand                              # 'self' refers to the current instance of the class. It allows access to the attributes and methods of the class in Python.
#         self.model = model

#     def full_name(self):
#         return f"{self.brand} {self.model}"
    
# myCar = Car("Toyota", "Corolla")
# print(myCar.full_name())

## Inheritance: Inheritance allows a class (child class) to inherit attributes and methods from another class (parent class). This promotes code reusability and establishes a hierarchical relationship between classes.

#3.
# class Car:
#     def __init__(self, brand, model):
#         self.brand = brand
#         self.model = model

#     def full_name(self):
#         return f"{self.brand} {self.model}"
    
# class ElectricCar(Car):                                     # Inheritance: ElectricCar inherits from Car
#     def __init__(self, brand, model, battery_size):
#         super().__init__(brand, model)                      # Call the constructor of the parent class (Car)
#         self.battery_size = battery_size                    # New attribute specific to ElectricCar

# my_tesla = ElectricCar("Tesla", "Model S", "100 kWh")
# print(my_tesla.full_name())                                 # Output: Tesla Model S
# print(my_tesla.battery_size)                                # Output: 100 kWh


## Encapsulation: Encapsulation is the concept of restricting direct access to some of an object's components and can prevent the accidental modification of data. In Python, this is typically done by prefixing an attribute with an underscore (_).

#4.
# class Car:
#     def __init__(self, brand, model):
#         self.__brand = brand
#         self.model = model

#     def get_brand(self):
#         return self.__brand + " !"                     # Accessing the private attribute within the class
    
#     def full_name(self):
#         return f"{self.__brand} {self.model}"
    
# class ElectricCar(Car):
#     def __init__(self, brand, model, battery_size):
#         super().__init__(brand, model)
#         self.battery_size = battery_size

# my_tesla = ElectricCar("Tesla", "Model S", "100 kWh")
# print(my_tesla.get_brand())                  # Output: Tesla !


## Polymorphism: Polymorphism allows methods to do different things based on the object it is acting upon, even if they share the same name. This is often achieved through method overriding in inheritance.
#5.
# class Car:
#     def __init__(self, brand, model):
#         self.__brand = brand
#         self.model = model

#     def get_brand(self):
#         return self.__brand + " !"                     # Accessing the private attribute within the class
    
#     def full_name(self):
#         return f"{self.__brand} {self.model}"
    
#     def fuel_type(self):
#         return "Petrol or Diesel"
    
# class ElectricCar(Car):
#     def __init__(self, brand, model, battery_size):
#         super().__init__(brand, model)
#         self.battery_size = battery_size

#     def fuel_type(self):
#         return "Electric charge"               # Overriding the fuel_type method
    
# my_tesla = ElectricCar("Tesla", "Model S", "100 kWh")
# safari = Car("Tata", "Safari")

# print(my_tesla.fuel_type())                  # Output: Electric charge
# print(safari.fuel_type())                    # Output: Petrol or Diesel



#6.
# class Car:
#     total_cars = 0

#     def __init__(self, brand, model):
#         self.__brand = brand
#         self.model = model
#         Car.total_cars += 1                        # Increment the class variable each time a new car is created

#     def get_brand(self):
#         return self.__brand + " !"                     # Accessing the private attribute within the class
    
#     def full_name(self):
#         return f"{self.__brand} {self.model}"
    
#     def fuel_type(self):
#         return "Petrol or Diesel"
    
# class ElectricCar(Car):
#     def __init__(self, brand, model, battery_size):
#         super().__init__(brand, model)
#         self.battery_size = battery_size

#     def fuel_type(self):
#         return "Electric charge"               
    
# my_tesla = ElectricCar("Tesla", "Model S", "100 kWh")
# safari = Car("Tata", "Safari")
# safari2 = Car("Tata", "Nexon")
# print(Car.total_cars)                           # Output: 3


## Static Methods: Static methods are methods that belong to the class rather than any specific instance. They do not require access to instance-specific data and are defined using the @staticmethod decorator.
#7.
# class Car:
#     total_cars = 0

#     def __init__(self, brand, model):
#         self.__brand = brand
#         self.model = model
#         Car.total_cars += 1                        # Increment the class variable each time a new car is created

#     def get_brand(self):
#         return self.__brand + " !"                     # Accessing the private attribute within the class
    
#     def full_name(self):
#         return f"{self.__brand} {self.model}"
    
#     def fuel_type(self):
#         return "Petrol or Diesel"
    
#     @staticmethod
#     def general_info():
#         return "Cars are vehicles used for transportation."
    
# class ElectricCar(Car):
#     def __init__(self, brand, model, battery_size):
#         super().__init__(brand, model)
#         self.battery_size = battery_size

#     def fuel_type(self):
#         return "Electric charge"  
    
# my_tesla = ElectricCar("Tesla", "Model S", "100 kWh")
# safari = Car("Tata", "Safari")
# print(Car.full_name(safari))               # Output: Tata Safari
# print(ElectricCar.full_name(my_tesla))     # Output: Tesla Model S
# print(Car.general_info())                           # Output: Cars are vehicles used for transportation.
# print(ElectricCar.general_info())                   # Output: Cars are vehicles used for transportation.


#8.
# class Car:
#     total_cars = 0

#     def __init__(self, brand, model):
#         self.__brand = brand
#         self.__model = model
#         Car.total_cars += 1                        # Increment the class variable each time a new car is created

#     def get_brand(self):
#         return self.__brand + " !"                     # Accessing the private attribute within the class
    
#     def full_name(self):
#         return f"{self.__brand} {self.__model}"
    
#     def fuel_type(self):
#         return "Petrol or Diesel"
    
#     @staticmethod
#     def general_info():
#         return "Cars are vehicles used for transportation."
    
#     @property
#     def model(self):
#         return self.__model
    
# class ElectricCar(Car):
#     def __init__(self, brand, model, battery_size):
#         super().__init__(brand, model)
#         self.battery_size = battery_size

#     def fuel_type(self):
#         return "Electric charge"  
    
# my_tesla = ElectricCar("Tesla", "Model S", "100 kWh")
# my_car = Car("Tata", "Safari")
# my_car.model = "City"                       # Modifying the model attribute

# print(my_car.model)                          # Output: City

