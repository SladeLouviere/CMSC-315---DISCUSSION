"""
=====================================================
UNIT 5 DISCUSSION: SEARCH ALGORITHMS (LINEAR vs BINARY)
=====================================================

INSTRUCTIONS:
In this assignment, you will implement and analyze two
fundamental search algorithms: linear search and binary search.

You will demonstrate your understanding by modifying the
provided code, running experiments on different dataset sizes,
and clearly explaining your results through code comments
and program output.
"""


def linear_search(lst, target):
    """
    TODO (Student):
    Implement a linear search algorithm.

    Requirements:
    - Search the list from beginning to end.
    - Return the index if the target is found.
    - Return -1 if the target is not found.
    - Add comments explaining why linear search
      has O(n) time complexity.
    """
    # Linear search has O(n) time complexity because it checks
    #   each element individually until the target is found.
    # In the worst case, the algorithm must search every element
    #   in the list if the target is at the end or does not exist.

    searches = 0
    
    for i in range(len(lst)):
        searches += 1
    
        if lst[i] == target:
            return i, searches
    
    return -1, searches


def binary_search(lst, target):
    """
    TODO (Student):
    Implement a binary search algorithm.

    Requirements:
    - Assume the list is already sorted.
    - Repeatedly reduce the search space by half.
    - Return the index if the target is found.
    - Return -1 if the target is not found.
    - Add comments explaining how each iteration
      reduces the search space.
    """
    # Binary search has O(log n) time complexity because it
    #   eliminates approximately half of the remaining elements
    #   during each iteration.
    # This makes it much more efficient than linear search
    #   when working with large, sorted datasets.

    left = 0
    right = len(lst) - 1
    searches = 0
    
    while left <= right:
        mid = (left + right) // 2
        
        if lst[mid] == target:
            searches += 1
            return mid, searches
        
        if lst[mid] < target:
            searches += 1
            left = mid + 1
        else:
            searches += 1
            right = mid - 1
    
    return -1, searches

def main():
    print("=== UNIT 5: SEARCH ALGORITHMS ===")

    # ===============================
    # TODO (Student): SMALL DATASET
    # ===============================
    #
    # Requirements:
    # 1. Create a small sorted dataset.
    # 2. Test both linear search and binary search.
    # 3. Search for:
    #    - a value that exists
    #    - a value that does not exist
    # 4. Use comments to clearly explain the results.

    print("\n=== SMALL DATASET TEST ===")
    print("TODO: Create a small dataset and test both searches.")

    small_data = ["A", "B", "C", "D", "E", "F", "G", "H", "I"]

    # The small dataset contains nine letters in alphabetical order.
    # Both algorithms will search for C, which exists in the list.
    # Linear search checks elements from the beginning.
    # Binary search starts in the middle and reduces the search area.
    
    letter = "C"
    print(f"\nFinding {letter} with linear and binary searches")
    
    index, searches = linear_search(small_data, letter)
    print(f"Linear Search - Index: {index}; Searches: {searches}")
    
    index, searches = binary_search(small_data, letter)
    print(f"Binary Search - Index: {index}; Searches: {searches}")

    # Z does not exist in the dataset.
    # Linear search must check all nine letters before returning -1.
    # Binary search eliminates half of the remaining possibilities
    #   with each iteration before determining that Z is not present.
    
    letter = "Z"
    print(f"\nFinding {letter} with linear and binary searches")
    
    index, searches = linear_search(small_data, letter)
    print(f"Linear Search - Index: {index}; Searches: {searches}")
    
    index, searches = binary_search(small_data, letter)
    print(f"Binary Search - Index: {index}; Searches: {searches}")

    # ===============================
    # TODO (Student): LARGE DATASET
    # ===============================
    #
    # Requirements:
    # 1. Create a much larger sorted dataset.
    # 2. Test both search algorithms.
    # 3. Compare the results.
    # 4. Use comments to explain why binary search becomes more
    #    efficient as datasets grow larger.

    print("\n=== LARGE DATASET TEST ===")
    print("TODO: Create a larger dataset and compare results.")

    large_data = []
    x = 0

    for i in range(10000):
        large_data.append(x)
        x += 1

    # This creates a sorted dataset containing 10,000 numbers,
    #   starting at 0 and ending at 9999.
    # Searching for 7370 demonstrates the difference between
    #   the two algorithms on a much larger dataset.
    # Linear search checks each number from the beginning.
    # Binary search repeatedly cuts the search area in half.
    # This demonstrates why binary search is more efficient
    #   as the size of a sorted dataset increases.
    
    number = 7370
    print(f"\nFinding {number} with linear and binary searches")
    
    index, searches = linear_search(large_data, number)
    print(f"Linear Search - Index: {index}; Searches: {searches}")
    
    index, searches = binary_search(large_data, number)
    print(f"Binary Search - Index: {index}; Searches: {searches}")
    

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Empty list
    # - Single-element list
    # - Value not present
    # - Value at the first position
    # - Value at the last position
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")
    print("TODO: Demonstrate and explain edge cases.")

    # EDGE CASE 1: Searching for the first element.
    #   Both algorithms can find 0 at index 0.
    #   Linear search only needs one comparison because the target
    #       is the first element. Binary search also finds it quickly
    #       because it repeatedly narrows the search range.

    number = 0
    print(f"\nFinding {number} with linear and binary searches")
    
    index, searches = linear_search(large_data, number)
    print(f"Linear Search - Index: {index}; Searches: {searches}")
    
    index, searches = binary_search(large_data, number)
    print(f"Binary Search - Index: {index}; Searches: {searches}")

    # EDGE CASE 2: Searching for the last element.
    #   Both algorithms find 9999 at index 9999.
    #   Linear search must check all 10,000 elements because
    #       the target is at the very end of the list.
    #   Binary search finds the target using far fewer comparisons.
    #   This demonstrates the difference between O(n) and O(log n).
    
    number = 9999
    print(f"\nFinding {number} with linear and binary searches")
    
    index, searches = linear_search(large_data, number)
    print(f"Linear Search - Index: {index}; Searches: {searches}")
    
    index, searches = binary_search(large_data, number)
    print(f"Binary Search - Index: {index}; Searches: {searches}")

if __name__ == "__main__":
    main()