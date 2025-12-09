###################################################
# def all_in(a, b):
#    for i in a:
#       if i not in b:
#          return False
#    return True

      
# lst_1 = [1, 2]
# lst_2 = [1, 2, 3]
# print(all_in(lst_1, lst_2))
# print(all_in(lst_2, lst_1))
###################################################
# def create_dictionary(key,value):
#     result={}
#     for i in range(len(key)):
#         result[key[i]] = value[i]
#     return result
###################################################
def print_pair(dictionary, target):
    """
    Print the key-value pair for a target key in the dictionary.
    If the target key is not found, print an error message.
    
    Args:
        dictionary: Dictionary to search in
        target: Key to look for
    """
    if target in dictionary:
        print(f"Key: {target}")
        print(f"Value: {dictionary[target]}")
    else:
        print("That pair does not exist!")

dictionary = {"spongebob": "squarepants", "patrick": "star", "squidward": "tentacles"}
print_pair(dictionary, "patrick")
print_pair(dictionary, "plankton")
print_pair(dictionary, "spongebob")
    
###################################################
def keys_v_values(dictionary):
    """
    Compare the sum of all keys versus the sum of all values in a dictionary.
    
    Args:
        dictionary: Dictionary with integer keys and values
        
    Returns:
        "keys" if sum of keys > sum of values
        "values" if sum of values > sum of keys
        "balanced" if sums are equal
    """
    sum_keys = 0
    sum_values = 0
    
    # Using a loop to calculate both sums
    for key in dictionary:
        sum_keys += key
        sum_values += dictionary[key]
    
    # Compare the sums and return appropriate string
    if sum_keys > sum_values:
        return "keys"
    elif sum_values > sum_keys:
        return "values"
    else:
        return "balanced"

# Example usage:
dictionary1 = {1:10, 2:20, 3:30, 4:40, 5:50, 6:60}
greater_sum = keys_v_values(dictionary1)
print(greater_sum)  # "values" (keys sum: 21, values sum: 210)

dictionary2 = {100:10, 200:20, 300:30, 400:40, 500:50, 600:60}
greater_sum = keys_v_values(dictionary2)
print(greater_sum)  # "keys" (keys sum: 2100, values sum: 210)

###################################################
def restock_inventory(current_inventory, restock_list):
    """
    Update an inventory dictionary by adding quantities from a restock list.
    
    Args:
        current_inventory: Dictionary with current item quantities
        restock_list: Dictionary with items and quantities to add
        
    Returns:
        Updated current_inventory dictionary
    """
    for item in restock_list:
        if item in current_inventory:
            # Item exists - add to current quantity
            current_inventory[item] += restock_list[item]
        else:
            # Item doesn't exist - add new item
            current_inventory[item] = restock_list[item]
    
    return current_inventory

# Example usage:
current_inventory = {
    "apples": 30,
    "bananas": 15,
    "oranges": 10
}

restock_list = {
    "oranges": 20,
    "apples": 10,
    "pears": 5
}

updated_inventory = restock_inventory(current_inventory, restock_list)
print(updated_inventory)
# Output: {"apples": 40, "bananas": 15, "oranges": 30, "pears": 5}

###################################################
def calculate_gpa(report_card):
    """
    Calculate the grade point average (GPA) for a student based on their course grades.
    
    Args:
        report_card: Dictionary where keys are course names and values are letter grades
        
    Returns:
        GPA as a float (average of all grade points)
    """
    # Grade point mapping
    grade_points = {
        "A": 4,
        "B": 3,
        "C": 2,
        "D": 1,
        "F": 0
    }
    
    total_points = 0
    total_courses = 0
    
    # Calculate total grade points and count courses
    for course in report_card:
        grade = report_card[course]
        total_points += grade_points[grade]
        total_courses += 1
    
    # Calculate and return GPA
    gpa = total_points / total_courses
    return gpa

# Example usage:
# Assuming the report_card from the example (may be cut off in the image)
# If we have 3 courses with grades A, A, B: (4+4+3)/3 = 11/3 = 3.3333...
report_card = {"Math": "A", "Science": "C", "History": "A", "Art": "B", "English": "C"}
print(calculate_gpa(report_card))
# Actual calculation: A(4) + C(2) + A(4) + B(3) + C(2) = 15 total points
# 15 points / 5 courses = 3.0 GPA

###################################################
def highest_rated(books):
    """
    Find the book with the highest rating from a list of book dictionaries.
    
    Args:
        books: List of dictionaries, each containing book data with 'title', 'author', and 'rating'
        
    Returns:
        Dictionary representing the book with the highest rating
    """
    if not books:  # Handle empty list case
        return None
    
    highest_book = books[0]  # Start with first book
    highest_rating = books[0]["rating"]
    
    # Iterate through all books to find the highest rating
    for book in books:
        if book["rating"] > highest_rating:
            highest_rating = book["rating"]
            highest_book = book
    
    return highest_book

# Example usage:
books = [
    {"title": "Tomorrow, and Tomorrow, and Tomorrow",
     "author": "Gabrielle Zevin",
     "rating": 4.18
    },
    {"title": "A Fortune For Your Disaster",
     "author": "Hanif Abdurraqib",
     "rating": 4.47
    },
    {"title": "The Seven Husbands of Evelyn Hugo",
     "author": "Taylor Jenkins Reid",
     "rating": 4.40
    }
]

result = highest_rated(books)
print(result)
# Output: {"title": "A Fortune For Your Disaster", "author": "Hanif Abdurraqib", "rating": 4.47}

###################################################
def index_to_value_map(lst):
    """
    Create a dictionary that maps the index of each element in a list to its value.
    
    Args:
        lst: List of elements
        
    Returns:
        Dictionary where keys are indices and values are the elements at those indices
    """
    result = {}
    for i in range(len(lst)):
        result[i] = lst[i]
    return result

# Alternative implementation using dictionary comprehension
def index_to_value_map_alt(lst):
    return {i: lst[i] for i in range(len(lst))}

# Alternative implementation using enumerate
def index_to_value_map_enumerate(lst):
    return {i: value for i, value in enumerate(lst)}

# Example usage:
lst = ["apple", "banana", "cherry"]
result = index_to_value_map(lst)
print(result)