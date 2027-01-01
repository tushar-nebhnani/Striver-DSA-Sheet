"""
Given an integer array nums of size n, return the majority element of the array.
The majority element of an array is an element that appears more than n/2 times in the array. The array is guaranteed to have a majority element.

Example 1:
Input: nums = [7, 0, 0, 1, 7, 7, 2, 7, 7]
Output: 7

Explanation:
The number 7 appears 5 times in the 9 sized array

Example 2:
Input: nums = [1, 1, 1, 2, 1, 2]
Output: 1

Explanation:
The number 1 appears 4 times in the 6 sized array
"""

# Time: O(n^2) - nested loops, about n^2/2 comparisons in the worst case
# Space: O(1)
def majority_element_BRUTE(nums):
    n = len(nums)
    for i in range(n):
        count = 0
        for j in range(i,n):
            if(nums[i] == nums[j]): count += 1

        if(count > n/2): return nums[i]

    return -1

# Time: O(n) on average - one pass to count, one pass over the keys (dict ops are O(1) on average)
#       O(n^2) in the worst case - if many keys hash-collide, each dict op degrades to O(n) (very rare in practice)
# Space: O(k), k = number of distinct values -> O(n) in the worst case
def majority_element_BETTER(nums):
    n = len(nums)
    seen = {}
    for i in range(n):
        seen[nums[i]] = seen.get(nums[i], 0) + 1

    for key in seen.keys():
        if(seen[key] > n/2): return key

    return -1

# Moore Voting Algorithm
# Time: O(n) - two passes, about 2n steps
# Space: O(1)
def majority_element_BEST(nums):
    n = len(nums)
    count = 0
    ele = 0
    for i in range(n):
        if count == 0:
            ele = nums[i]
            count = 1
        elif nums[i] == ele: count += 1
        else: count -= 1

    maxCount = 0
    for i in range(len(nums)):
        if(nums[i] == ele):
            maxCount += 1

    if(maxCount > n/2): return ele

    return -1

nums = [7, 0, 0, 1, 7, 7, 2, 7, 7]
print(majority_element_BEST(nums))