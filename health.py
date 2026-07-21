import numpy as np

class User:
    def __init__(self, name, age, height, weight):
        self.name = name
        self.age = age
        self.height = height
        self.weight = weight

    def show_details(self):
        print("\nUSER DETAILS")
        print("Name :", self.name)
        print("Age :", self.age)
        print("Height :", self.height)
        print("Weight :", self.weight)