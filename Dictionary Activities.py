# Activity 1: Fill in the Blanks
student = {
    "name": "Ana",
    "age": 20,
    "course": "IT"
}
# Filling the blank with "name" to get Ana
print(f"Activity 1: {student['name']}")


# Activity 2: Add and Update
student_info = {"name": "Ana", "age": 20}

# 1. Add "grade": 95
student_info["grade"] = 95
# 2. Change age to 21
student_info["age"] = 21

print(f"Activity 2: {student_info}")


#Activity 3: Loop Through Dictionary
car = {"brand": "Toyota", "model": "Corolla", "year": 2020}

print("Activity 3 Output:")
for key, value in car.items():
    print(f"{key} : {value}")


#Activity 4 (Challenge): Mini Phonebook
phonebook = {
    "John": "0917-123-4567",
    "Maria": "0918-987-6543",
    "Mark": "0922-555-0000"
}

# Asking user for input
name = input("\nEnter name to search in phonebook: ")

# Checking if name exists and printing result
if name in phonebook:
    print(f"Number: {phonebook[name]}")
else:
    print("Contact not found.")