# Unit 6 Discussion: Dictionaries as Hash Tables

## Overview

This assignment uses Python dictionaries to demonstrate hash table behavior.

## Learning Objectives

- Insert key-value pairs
- Retrieve values efficiently
- Update existing values
- Remove entries
- Understand hashing concepts

## Requirements

1. Create and populate a dictionary.
2. Demonstrate lookup operations.
3. Demonstrate update operations.
4. Demonstrate delete operations.
5. Test edge cases.
6. Create a real-world scenario.

## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Explain how hash tables behave, what collisions are, and how hash tables can improve efficiency.

<!-- Reflection: -->

I learned how Python dictionaries function as hash tables and how to perform basic operations such as inserting, looking up, updating, and deleting key-value pairs. Another skill was handling edge cases, such as searching for a key that does not exist without causing an error.

One challenge I encountered was understanding how to safely handle missing keys, which led me to create a redundant function. I overcame this by reviewing the different dictionary methods and testing them in my code.

Hash tables work by using a hash function to convert keys into hash values that help determine where information is stored. Collisions happen when two different keys map to the same location. Although collisions can slow down performance, hash tables generally provide efficient lookups, insertions, and deletions with an average time complexity of O(1). Overall, this assignment helped me understand why dictionaries are useful for organizing and retrieving data efficiently.

<!-- Implementation: -->

My design approach was to store information about a book, including its ISBN, title, author, publication year, page count, and genres. I chose a book as my real-world application because it provides a practical way to organize related information using key-value pairs. I implemented the program using a dictionary and demonstrated how to insert, retrieve, update, and delete information. I also created a separate function to remove key-value pairs. However, I learned that the built-in pop() and get() methods can handle missing keys by returning default values, making my custom function somewhat redundant.