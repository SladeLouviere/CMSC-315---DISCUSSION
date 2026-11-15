# Unit 5 Discussion: Search Algorithms

## Overview

This assignment compares linear search and binary search.

## Learning Objectives

- Implement linear search
- Implement binary search
- Compare performance
- Analyze algorithm efficiency

## Requirements

1. Test both algorithms on a small dataset.
2. Test both algorithms on a large dataset.
3. Demonstrate edge cases.
4. Analyze performance.
5. Create a real-world search scenario.


## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Explain when to use linear versus binary search, including tradeoffs in real-world scenarios.

<!-- Reflection: -->
My design approach was to create a Python program that compares linear search and binary search using datasets of different sizes. The program tests both algorithms with a small alphabetical dataset and a larger numerical dataset containing 10,000 values. It also tests edge cases, such as searching for the first and last elements. By tracking the number of searches each algorithm performs, the program demonstrates how their efficiency differs depending on the dataset and the target's location. Linear search examines each element sequentially, while binary search repeatedly divides the search area in half.

Binary search is generally faster because it eliminates approximately half of the remaining search area during each iteration, giving it a time complexity of O(log n). In comparison, linear search has a time complexity of O(n) because it may need to examine every element. However, linear search remains useful when data is small, unsorted, or frequently changing. For example, searching through a short, unsorted list of customer names would make linear search more practical than sorting the list just to perform a binary search.

Binary search is not usable on unsorted data because it relies on comparing the middle element and determining which half to eliminate. Without sorted data, that decision cannot be made reliably. Binary search also requires data that supports efficient access to middle elements, making it unsuitable for certain sequential data structures, such as linked lists.

<!-- Implementation: -->
I implemented two search algorithms: linear search and binary search. I created separate functions for each algorithm and included a search counter to track the number of checks performed for visualization.

For linear search, I initialized the counter to zero and used a for loop to examine each element from the beginning of the list. I incremented the counter each time I checked an element. When the target was found, the function returned its index and search count. If it was not found, it returned -1 and the total number of checks.

For binary search, I initialized left and right boundaries to define the search range. I used a while loop to calculate the middle index and compare its value with the target. The counter increased with each iteration. Depending on the comparison, I adjusted the boundaries to eliminate half of the remaining search area. The function returned the target's index and search count, or -1 if it was not found.

I tested both algorithms using a small alphabetical dataset and a larger numerical dataset containing 10,000 values. I also tested edge cases by searching for the first and last elements.

Finally, I compared the search counts and showed that binary search generally required significantly fewer iterations than linear search on larger, sorted datasets.