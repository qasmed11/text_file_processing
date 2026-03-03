
# # open the file
#  file = open("./data/my_file.txt")

# print(file.name)
# print(file.mode)

# file.close()

# 
# 
# Dictionaries are Python's implementation of a data structure that is more generally known as an associative array. A dictionary consists of a collection of key-value pairs. Each key-value pair maps the key to its associated value.

# You can define a dictionary by enclosing a comma-separated list of key-value pairs in curly braces {}. A colon : separates each key from its associated value:
# my_dict = {"name": "Alice", "age": 30, "city": "New York"}
# print(my_dict)
# You can also construct a dictionary with the built-in dict() function. The argument to dict() should be a sequence of key-value pairs. A list of tuples works well for this:
# my_dict = dict([("name", "Alice"), ("age", 30), ("city", "New York")])

# Add the following key/value pair to the dictionary below. "oceans": ["Pacific", "Atlantic", "Indian", "Arctic"]


# Use a Class method to generate a list of tuples that consists of each key:value pair
# patient= {"name": "John Doe", "age": 25, "height": 64, "symptoms": "cough" }
# patient["height"]= 72


# class_list = patient.items()
# print(class_list)   
    
#     #Use a Class method to print the value of "name'
# print(patient['name'])

# # Use a Class method to look for the key "weight", and supply a default arguement of 150 if the value is not found
# print(patient.get("weight", 150))
# # Use a Class method to remove everything from the dictionary

# patient.clear()
# print(patient)


# Use a for loop to move through the dictionary.
# If the value is above 2000, add the value to a new list minus 500
# stock_qty= {"cookies": 3200, "bread": 500, "crackers": 52000, "chips": 2000}

# new_list = []
# for key, value in stock_qty.items():
#     if value > 2000:
#         new_list.append(value - 500)  
# print(new_list)  



# # Loop through the list

# # Create a dictionary to keep track of how many times a number appears in a list

# # Print the final dictionary
# # Things to consider:

# # How to check if an integer already exists in the new dictionary
# # What is the first value when the key gets added to the dictionary?
# # How to increase the value of each key on each iteration of the loop?

# list= [10, 9, 88, 20, 9, 20, 22, 101, 68, 10, 108, 33, 9, 53]

# number_count = {}
# for number in list:
#     if number in number_count:
#         number_count[number] += 1
#     else:
#         number_count[number] = 1    
# print(number_count)
    

