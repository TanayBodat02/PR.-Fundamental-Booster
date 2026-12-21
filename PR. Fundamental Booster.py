print("welcome to the Interactive Data Collector!")

name = input("Please enter your name:")
age = int(input("Please enter your age: "))
height = float(input("Please enter your height in meters: "))
num = int(input("Please enter a number: "))

print("Thank you! Here is the information we provided:")

print(f"Name:{name}",type(name),f"Memory Address: {id(name)}")
print(f"Age: {age}",type(age),f"Memory Address: {id(age)}")
print(f"Height: {height}",type(height),f"Memory Address: {id(height)}")
print(f"Number: {num}",type(num),f"Memory Address: {id(num)}")

dob = 2026-age
print(f"Your birth year is approximately:{dob}(based on your age of {age})")

print("Thank you for using the Personal Data Collector, Have a great day!")