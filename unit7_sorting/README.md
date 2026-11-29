# Unit 7 Discussion: Sorting Algorithms

## Overview

This assignment compares Bubble Sort and Merge Sort.

## Learning Objectives

- Implement Bubble Sort
- Implement Merge Sort
- Understand divide-and-conquer
- Compare algorithm efficiency

## Requirements

1. Test Bubble Sort and Merge Sort.
2. Use multiple datasets.
3. Demonstrate edge cases.
4. Analyze performance.
5. Create a real-world sorting example.

## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Compare and constrast each sorting algorithm based on efficiency differences, tradeoffs made, and when to each.

<!-- Reflection -->
While completing this assignment, I learned how Bubble Sort and Merge Sort organize data and how their approaches differ. I gained a better understanding of loops, recursion, comparing values, swapping elements, and dividing lists into smaller sections. I also learned how to test algorithms using different datasets and edge cases.

One challenge I encountered was understanding how Merge Sort uses recursion to divide a list and then combine the smaller sorted lists. I overcame this by reviewing each step and following how the left and right halves are sorted and merged.

Bubble Sort is easier to understand and implement, but it is less efficient for larger datasets because its time complexity is O(n^2). Merge Sort is more efficient for larger datasets, with a time complexity of O(n log n), but it requires additional memory and is more complex to implement. I would use Bubble Sort for small datasets and Merge Sort when sorting larger amounts of data efficiently.

A real-world use case for Merge Sort would be organizing a large customer database alphabetically by last name. It can sort thousands of records efficiently, making it easier to search and manage customer information. Merge Sort is one of the best general-purpose sorting algorithms in my eyes. Its O(n log n) time complexity across best, average, and worst cases makes it consistant for large datasets. Although other algorithms may perform better under specific conditions, Merge Sort offers a strong balance of efficiency, predictability, and scalability.