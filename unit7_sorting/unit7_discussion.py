"""
===========================================================
UNIT 7 DISCUSSION: SORTING ALGORITHMS (BUBBLE SORT VS MERGE SORT)
===========================================================

STUDENT INSTRUCTIONS:

This project explores two fundamental sorting algorithms:
- Bubble Sort (iterative, comparison-based)
- Merge Sort (recursive, divide-and-conquer)

Your goal is to demonstrate both your coding ability and your
understanding of algorithm efficiency and behavior.
"""


def bubble_sort(lst):
    """
    TODO (Student):
    Implement Bubble Sort.

    Requirements:
    - Create a copy of the original list.
    - Compare adjacent elements.
    - Swap elements when they are out of order.
    - Continue until the list is sorted.
    - Return the sorted list.
    - Add meaningful comments.

    """
    # Create a copy so the original list remains unchanged.
    lst_copy = lst.copy()

    # Repeat passes through the list until all values are sorted.
    for i in range(len(lst_copy) - 1):

        # Compare adjacent elements in the unsorted portion.
        for j in range(len(lst_copy) - 1 - i):

            # Swap the elements if they are in the wrong order.
            k = j + 1
            if lst_copy[j] > lst_copy[k]:
                temp = lst_copy[j]
                lst_copy[j] = lst_copy[k]
                lst_copy[k] = temp

    # Return the sorted copy of the original list.
    return lst_copy


def merge_sort(lst):
    """
    TODO (Student):
    Implement Merge Sort.

    Requirements:
    - Use recursion.
    - Divide the list into smaller halves.
    - Sort each half recursively.
    - Merge the sorted halves together.
    - Return the sorted list.
    - Add meaningful comments.

    """
    length = len(lst)

    # Base case: Lists with fewer than two elements are already sorted.
    if length < 2:
        return lst
    
    # Divide the list into two smaller halves.
    mid = length//2
    left = lst[0:mid]
    right = lst[mid:length]

    # Recursively sort each half.
    left = merge_sort(left)
    right = merge_sort(right)

    # Merge the two sorted halves into one sorted list.
    return merge(left, right)



def merge(left, right):
    """
    TODO (Student):
    Implement the merge step used by Merge Sort.

    Requirements:
    - Compare values from the left and right lists.
    - Build a new sorted result list.
    - Append any remaining values.
    - Return the merged sorted list.
    - Add meaningful comments.
    """
    # Create an empty result list with enough space for both halves.
    merged_list = [None] * len(left + right)
    
    i = j = 0
    # Continue merging until every element has been added.
    while i + j < len(merged_list):

        # Take the left value if the right list is empty
        # or the left value is smaller.
        if j == len(right) or (i < len(left) and left[i] < right[j]):
            merged_list[i+j] = left[i]
            i += 1
        else:
            # Otherwise, take the next value from the right list.
            merged_list[i+j] = right[j]
            j += 1

    # Return the combined sorted list.
    return merged_list


def main():
    print("=== UNIT 7: SORTING ALGORITHMS ===")

    # ===============================
    # TODO (Student): DATASET #1
    # ===============================
    #
    # Requirements:
    # 1. Create an unsorted list containing at least 7 values.
    # 2. Display the original list.
    # 3. Sort the list using Bubble Sort.
    # 4. Sort the same list using Merge Sort.
    # 5. Clearly label and display all results.

    print("\n=== DATASET #1 ===")
    print("TODO: Create an unsorted dataset and test both sorting algorithms.")

    # Create the dataset using integer values.
    numbers = [38, 12, 27, 43, 9, 31, 18]

    # Display the original list and the results from both algorithms.
    print(f"\nFirst dataset - Unsorted - {numbers}")

    print(f"\nFirst dataset - Bubble Sort - {bubble_sort(numbers)}")

    print(f"\nFirst dataset - Merge Sort - {merge_sort(numbers)}")

    # ===============================
    # TODO (Student): DATASET #2
    # ===============================
    #
    # Requirements:
    # 1. Create a second dataset.
    # 2. Use different values than Dataset #1.
    # 3. Sort using both algorithms.
    # 4. Compare the results.

    print("\n=== DATASET #2 ===")
    print("TODO: Create a second dataset and compare sorting results.")

    # Create a dataset using character values.
    characters = ['a', 'f', 'd', 'w', 't', 'l', 'r']

    # Display the original character list and both sorting results.
    print(f"\nSecond dataset - Unsorted - {characters}")

    print(f"\nSecond dataset - Bubble Sort - {bubble_sort(characters)}")

    print(f"\nSecond dataset - Merge Sort - {merge_sort(characters)}")
    
    # Check whether both algorithms produce the same sorted result.
    print(f"\nDo both algorithms produce the same result? "
      f"{bubble_sort(characters) == merge_sort(characters)}")

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Empty list
    # - Already sorted list
    # - Reverse-sorted list
    # - List with duplicate values
    # - Single-element list
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")
    print("TODO: Demonstrate and explain edge cases.")

    # Edge Case 1: Empty list
    # Test how both algorithms handle a list with no elements.
    empty_list = []
    print("\nEdge Case 1 - Empty List")
    print(f"Original - {empty_list}")
    print(f"Bubble Sort - {bubble_sort(empty_list)}")
    print(f"Merge Sort - {merge_sort(empty_list)}")
    # Both algorithms return an empty list because there are no values to sort.

    # Edge Case 2: Already sorted list
    # Test how both algorithms handle values already in ascending order.
    sorted_list = [1, 2, 3, 4, 5]
    print("\nEdge Case 2 - Already Sorted List")
    print(f"Original - {sorted_list}")
    print(f"Bubble Sort - {bubble_sort(sorted_list)}")
    print(f"Merge Sort - {merge_sort(sorted_list)}")
    # Both algorithms return the list in its original order.

    # Edge Case 3: Reverse-sorted list
    # Test how both algorithms handle values in descending order.
    reverse_list = [5, 4, 3, 2, 1]
    print("\nEdge Case 3 - Reverse-Sorted List")
    print(f"Original - {reverse_list}")
    print(f"Bubble Sort - {bubble_sort(reverse_list)}")
    print(f"Merge Sort - {merge_sort(reverse_list)}")
    # Both algorithms rearrange the values into ascending order.

    # Edge Case 4: Duplicate values
    # Test whether both algorithms preserve repeated values.
    duplicate_list = [4, 2, 4, 1, 2, 1]
    print("\nEdge Case 4 - Duplicate Values")
    print(f"Original - {duplicate_list}")
    print(f"Bubble Sort - {bubble_sort(duplicate_list)}")
    print(f"Merge Sort - {merge_sort(duplicate_list)}")
    # Both algorithms sort the values while preserving all duplicates.


if __name__ == "__main__":
    main()