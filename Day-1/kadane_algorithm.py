"""
Given an integer array nums, find the subarray with the largest sum and return the sum of the elements present in that subarray.
A subarray is a contiguous non-empty sequence of elements within an array.

Example 1:
Input: nums = [2, 3, 5, -2, 7, -4]
Output: 15

Explanation:
The subarray from index 0 to index 4 has the largest sum = 15

Example 2:
Input: nums = [-2, -3, -7, -2, -10, -4]
Output: -2

Explanation:
The element on index 0 or index 3 make up the largest sum when taken as a subarray
"""
import math

# Time: O(n^3) - three nested loops over i, j, k
# Space: O(1) - only a few variables
def max_sum_BRUTE(nums):
    maxSum = -math.inf
    for i in range(len(nums)):
        for j in range(i, len(nums)):
            currSum = 0
            for k in range(i, j + 1):
                currSum += nums[k]

            maxSum = max(maxSum, currSum)

    return maxSum

# Time: O(n^2) - two nested loops; the running sum removes the k loop
# Space: O(1) - only a few variables
def max_sum_BETTER(nums):
    maxSum = -math.inf
    for i in range(len(nums)):
        currSum = 0
        for j in range(i, len(nums)):
            currSum += nums[j]
            maxSum = max(maxSum, currSum)

    return maxSum

# Time: O(n) - a single pass over the array (Kadane's algorithm)
# Space: O(1) - only a few variables
def max_sum_OPTIMAL(nums):
    maxSum = -math.inf
    currSum = 0
    for i in range(len(nums)):
        currSum += nums[i]
        maxSum = max(currSum, maxSum)

        if(currSum < 0): currSum = 0

    return maxSum

# Time: O(n) - a single pass, plus an O(n) slice for the result
# Space: O(1) extra - the returned subarray is output and can be up to O(n)
def max_sum_print(nums):
    maxSum = -math.inf
    currSum = 0
    ansStartIdx = ansEndIdx = -1
    startIdx = 0
    for i in range(len(nums)):
        # A fresh subarray starts here whenever the running sum was reset
        if currSum == 0: startIdx = i
        currSum += nums[i]

        # Record the best answer BEFORE resetting, so all-negative arrays still work
        if(currSum > maxSum):
            maxSum = currSum
            ansStartIdx = startIdx
            ansEndIdx = i

        if(currSum < 0):
            currSum = 0

    # Slice end is exclusive, so +1 to include nums[ansEndIdx]
    return nums[ansStartIdx : ansEndIdx + 1]

nums = [2, 3, 5, -2, 7, -4]
# print(max_sum(nums))
print(max_sum_print(nums))