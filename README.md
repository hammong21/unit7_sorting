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

## My Reflection

While implementing the Bubble Sort, I reinforced the idea that a simple comparison‑based loop can be made stable by never swapping equal elements. The biggest challenge was remembering to copy the input list so the original data remained unchanged for the second algorithm, which I solved by using lst[:]. Merge Sort required understanding of recursion and the merge step. Keeping the merge stable by using <= instead of < ensured that items with identical ratings kept their original order. Running both algorithms on a random dataset highlighted the dramatic difference in execution time as the list grew. Bubble Sort’s O(N^2) cost is noticeable, whereas Merge Sort stayed linear. For small personal playlists Bubble Sort is acceptable, but for massive trending lists the divide‑and‑conquer approach is essential. Edge case testing confirmed that both implementations handle empty and single‑item lists, and that duplicates remain in their original order, satisfying the platform’s stability requirement.