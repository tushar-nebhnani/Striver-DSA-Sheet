"""
Given an integer array nums. Find the subarray with the largest product, and return the product of the elements present in that subarray.

A subarray is a contiguous non-empty sequence of elements within an array.

Example 1:
Input: nums = [4, 5, 3, 7, 1, 2]
Output: 840

Explanation:
The largest product is given by the whole array itself

Example 2:
Input: nums = [-5, 0, -2]
Output: 0

Explanation:
The largest product is achieved with the following subarrays [0], [-5, 0], [0, -2], [-5, 0, -2].
"""
import math

# Time: O(n^3) - three nested loops over i, j, k
# Space: O(1) - only a few variables
def max_product_BRUTE(nums):
    maxProd = -math.inf
    for i in range(len(nums)):
        for j in range(i, len(nums)):
            currProd = 1
            for k in range(i, j + 1):
                currProd *= nums[k]

            maxProd = max(maxProd, currProd)

    return maxProd

# Time: O(n^2) - two nested loops; the running product removes the k loop
# Space: O(1) - only a few variables
def max_product_BETTER(nums):
    maxProd = -math.inf
    for i in range(len(nums)):
        currProd = 1
        for j in range(i, len(nums)):
            currProd *= nums[j]
            maxProd = max(maxProd, currProd)

    return maxProd

# Prefix-suffix product
# Time: O(n) - a single pass, building the prefix and suffix products together
# Space: O(1) - only a few variables
def max_product_OPTIMAL(nums):
    prefix = sufix = 1
    n = len(nums)
    maxProd = -math.inf
    for i in range(n):
        if(prefix == 0): prefix = 1
        if(sufix == 0): sufix = 1

        prefix *= nums[i]
        sufix *= nums[n-i-1]

        maxProd = max(maxProd, sufix, prefix)

    return maxProd


nums = [4, 5, 3, -1, 7, 1, 2]
print(max_product_OPTIMAL(nums))