class Person:
    def __init__(self, name, age, city):
        self.name = name
        self.age = age
        self.city = city
        
    def introduce(self):
        print(f"My name is {self.name}, I am {self.age}, from {self.city}.")
    def birthday(self):
        self.age += 1
    def change_city(self, new_city):
        self.city = new_city 
    def increase_age(self, years):
        self.age += years
    def is_adult(self):
        return self.age >= 18
        

person1 = Person("Alisher", 23, "Uralsk")
person2 = Person("Leyla", 21, "Oskemen")

person1.change_city("London")
person1.increase_age(10)
person1.introduce()

print(person1.is_adult())

