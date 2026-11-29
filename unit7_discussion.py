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
    # Make a shallow copy of the list
    arr = lst[:]
    n = len(arr)

    # iteratively place the largest remaining element at the end
    for i in range(n):
        swapped = False                     # keep track of whether we made a swap
        for j in range(0, n - i - 1):       # last i elements are already sorted
            if arr[j] > arr[j + 1]:         # compare items
                arr[j], arr[j + 1] = arr[j + 1], arr[j]  # swap
                swapped = True
        if not swapped:                     # list is already sorted → stop early
            break
    return arr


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
    
    if len(lst) <= 1:
        return lst[:]

    mid = len(lst) // 2
    left_sorted = merge_sort(lst[:mid])   # sort left half
    right_sorted = merge_sort(lst[mid:])   # sort right half

    # Combine the two sorted halves
    return merge(left_sorted, right_sorted)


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

    merged = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:         
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    # Append any leftovers from either list
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged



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

    print("\n=== DATASET #1 ===\n")

    dataset1 = [42, 7, 19, 3, 81, 14, 55]      # values, unsorted
    print("Dataset 1 Start: ", dataset1)

    bubble_sorted = bubble_sort(dataset1)
    print("Bubble Sort :", bubble_sorted)

    merge_sorted = merge_sort(dataset1)
    print("Merge Sort  :", merge_sorted)


    # ===============================
    # TODO (Student): DATASET #2
    # ===============================
    #
    # Requirements:
    # 1. Create a second dataset.
    # 2. Use different values than Dataset #1.
    # 3. Sort using both algorithms.
    # 4. Compare the results.

    print("\n=== DATASET #2 ===\n")

    dataset2 = [12, 5, 23, 5, 18, 30, 2, 11]   # includes duplicates

    print("Dataset 2 Start: ", dataset2)

    print("Bubble Sort :", bubble_sort(dataset2))
    print("Merge Sort  :", merge_sort(dataset2))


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

    edge_cases = {
        "empty list": [],
        "already sorted": [1, 2, 3, 4, 5],
        "reverse sorted": [9, 8, 7, 6, 5],
        "single element": [42],
        "duplicates": [4, 2, 4, 2, 4]
    }

    for name, lst in edge_cases.items():
        print(f"\n{name.title()}:")
        print("  Original :", lst)
        print("  Bubble :", bubble_sort(lst))
        print("  Merge  :", merge_sort(lst))


if __name__ == "__main__":
    main()