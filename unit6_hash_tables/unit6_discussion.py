"""
====================================================
UNIT 6 DISCUSSION: Python Dictionaries as Hash Tables
====================================================

INSTRUCTIONS:
In this activity, you will work with Python dictionaries
to simulate the behavior of a hash table.

You will modify the provided starter code to demonstrate
common operations and explain key concepts.

Follow all TODO prompts in the code and ensure your output
clearly communicates what your program is doing at each step.

----------------------------------------------------
"""


def main():
    print("=== UNIT 6: DICTIONARIES AS HASH TABLES ===")

    # ===============================
    # TODO (Student): CREATE A HASH TABLE
    # ===============================
    #
    # Requirements:
    # 1. Create an empty dictionary.
    # 2. Add at least 5 key-value pairs.
    # 3. Add comments explaining how a dictionary
    #    behaves like a hash table.
    # 4. Display the contents of the dictionary.

    print("\n=== INSERT OPERATIONS ===")
    print("TODO: Create a dictionary and add multiple key-value pairs.")
    
    # Initialize a new dictionary called book
    # Add common traits of the book: ISBN, title, author, 
    #   publication year, pages, genres as a list
    # To add to a dictionary, have the dictionary and key name, 
    #   inside square brackets, and assign it a value
    # Dictionaries have similar time-complexity as hash functions to 
    #   allow O(1) constant time-complexity lookups and insertions
    book = {}
    book["isbn"] = "0061743526"
    book["title"] = "To Kill a Mockingbird"
    book["author"] = "Harper Lee"
    book["pub_yr"] = 1960
    book["edition_pub_date"] = "2010-05-11"
    book["pages"] = 336
    book["genres"] = ["Fiction", "Classics", "Historical Fiction", "Coming of Age"]

    print("Dictionary created: 'book'")
    # book.items() returns a list of tuples
    # for loop is used to display them
    for items in book.items():
        print(f"\t{items}")

    # ===============================
    # TODO (Student): LOOKUP OPERATIONS
    # ===============================
    #
    # Requirements:
    # 1. Retrieve at least two existing keys.
    # 2. Clearly display the lookup results.
    # 3. Add meaningful comments to explain how the lookup works.

    print("\n=== LOOKUP OPERATIONS ===")
    print("TODO: Demonstrate successful key lookups.")

    # Python hashes the key to jump straight to its value in O(1) 
    #   time instead of searching item-by-item
    # The get() methods returns the value associated with the key
    print("\nWhat year was the book first published?")
    print(f"\t{book.get("pub_yr")}")

    # Another way to get a value is to refer to its key name, 
    #   inside square brackets
    print("\nWhat are the book's associated genres?")
    
    # Getting genres' value will return a list, so use a for loop
    #   to display it
    x = book["genres"]
    for genre in x:
        print(f"\t{genre}")

    # ===============================
    # TODO (Student): UPDATE OPERATIONS
    # ===============================
    #
    # Requirements:
    # 1. Update the value associated with an existing key.
    # 2. Display the dictionary before and after the update.
    # 3. Use comments to explain what happens when an existing key is assigned
    #    a new value.

    print("\n=== UPDATE OPERATIONS ===")
    print("TODO: Demonstrate updating an existing key.")

    print("\nThe 13-digit ISBN should be used. Lets update it.")
    # book.items() returns a list of tuples
    # for loop is used to display them    
    for items in book.items():
        print(f"\t{items}")

    # When an existing key is assigned a new value, that value
    #   is put in place rather than creating a duplicate key.
    print("\nUpdating...")
    book.update({"isbn": "9780061743528"})

    for items in book.items():
        print(f"\t{items}")

    # ===============================
    # TODO (Student): DELETE OPERATIONS
    # ===============================
    #
    # Requirements:
    # 1. Delete at least one key-value pair.
    # 2. Display the dictionary before and after deletion.
    # 3. Use comments to explain what happens when a key is removed.

    print("\n=== DELETE OPERATIONS ===")
    print("TODO: Demonstrate deleting a key-value pair.")

    print("\nBook Dictionary before deletions:")

    for items in book.items():
        print(f"\t{items}")

    print("\nDeleting original publication year")
    # calls the function created below
    # Removing a key deletes both the key and its associated value from the hash table
    dict_remove("pub_yr", book)

    print("\nBook Dictionary after deletions:")

    for items in book.items():
        print(f"\t{items}")


    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Lookup a missing key
    # - Delete a missing key safely
    # - Update a missing key
    # - Use an empty dictionary
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASES ===")
    print("TODO: Demonstrate and explain edge cases.")

    # Edge Case 1: Looking up a missing key safely with .get()
    # Using book["publisher"] would crash with a KeyError, 
    #   so .get() provides an alternative.
    # If the key 'publisher' doesn't exist, 'Unknown Publisher' 
    #   will be returned
    publisher = book.get("publisher", "Unknown Publisher")
    print(f"\nPublisher lookup (missing key): {publisher}")

    # Edge Case 2: Deleting a missing key safely with .pop()
    # Using book.pop("price") alone raises a KeyError if the key does 
    #   not exist. Passing None as a second argument prevents a crash.
    removed_value = book.pop("price", None)
    print(f"\nAttempted to delete missing key 'price'. Returned: {removed_value}")

# Function created to remove value pairs given a key and dictionary
# Redundant function with pop()'s default return arguments 
def dict_remove(key, book):
    if key in book.keys():
        book.pop(key)
    else:
        print(f"{key} not found.")

if __name__ == "__main__":
    main()