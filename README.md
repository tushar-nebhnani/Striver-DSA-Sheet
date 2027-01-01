# Striver DSA Sheet

My solutions to problems from Striver's DSA Sheet. I'm working through them as part of the **Commit 45** challenge by [takeUforward](https://takeuforward.org/).

All solutions are in Python. Each problem is in its own file, and each file starts with the problem statement and examples.

## Approach

For most problems I write up to three solutions, going from slowest to fastest:

- **BRUTE**: the straightforward way, which is usually nested loops.
- **BETTER**: a faster version of the brute force, often using a running value or a hash map.
- **OPTIMAL / BEST**: the best known solution.

Every function has a comment above it that gives its time and space complexity.

## Progress

### Day 1

| Problem | File | Best solution | Time | Space |
| --- | --- | --- | --- | --- |
| Maximum Subarray Sum (Kadane's Algorithm) | [kadane_algorithm.py](Day-1/kadane_algorithm.py) | Kadane's algorithm | O(n) | O(1) |
| Majority Element I (more than n/2) | [majority_element_1.py](Day-1/majority_element_1.py) | Moore's Voting Algorithm | O(n) | O(1) |
| Majority Element II (more than n/3) | [majority_element_2.py](Day-1/majority_element_2.py) | Extended Moore's Voting Algorithm | O(n) | O(1) |
| Maximum Product Subarray | [max_product.py](Day-1/max_product.py) | Prefix and suffix products | O(n) | O(1) |

## Running a solution

```bash
python3 Day-1/kadane_algorithm.py
```
