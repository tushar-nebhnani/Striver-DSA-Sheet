"""
Given an array of integers nums and an integer target. Return the indices(0 - indexed) of two elements in nums such that they add up to target.
Each input will have exactly one solution, and the same element cannot be used twice. Return the answer in any order.

Example 1:
Input: nums = [1, 6, 2, 10, 3], target = 7
Output: [0, 1]

Explanation:
nums[0] + nums[1] = 1 + 6 = 7

Example 2:
Input: nums = [1, 3, 5, -7, 6, -3], target = 0
Output: [1, 5]

Explanation:
nums[1] + nums[5] = 3 + (-3) = 0
"""
# Time: O(n^2) - two nested loops, about n^2/2 pairs checked in the worst case
# Space: O(1) - only loop variables
def two_sum_BRUTE(nums, target):
    for i in range(len(nums)):
        for j in range(i, len(nums)):
            # Skip the same index (not the same value), so one element isn't used twice
            if i == j: continue
            if nums[i] + nums[j] == target: return [i,j]

    return [-1,-1]

# Time: O(n^2) - two nested loops; starting j at i+1 removes the i == j check
# Space: O(1) - only loop variables
def two_sum_BETTER(nums, target):
    for i in range(len(nums)):
        for j in range(i+1, len(nums)):
            if nums[i] + nums[j] == target: return [i,j]

    return [-1,-1]

# Time: O(n) on average - a single pass; dict lookups and inserts are O(1) on average
# Space: O(n) - the dict can hold up to n values in the worst case
def two_sum_OPTIMAL(nums, target):
    seen = {}  # key: value, value: its index

    for i in range(len(nums)):
        due = target - nums[i]
        # Check before inserting nums[i], so it can't pair with itself
        if due in seen:
            return [seen[due], i]
        seen[nums[i]] = i

    return [-1,-1]


nums = [1, 3, 5, -7, 6, -3]
target = 0
print(two_sum_OPTIMAL(nums, target))