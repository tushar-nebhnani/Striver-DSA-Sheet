"""
Sort an array of 0's 1's and 2's
Given an array nums consisting of only 0, 1, or 2. Sort the array in non-decreasing order.
The sorting must be done in-place, without making a copy of the original array.

Example 1:
Input: nums = [1, 0, 2, 1, 0]
Output: [0, 0, 1, 1, 2]

Explanation:
The nums array in sorted order has 2 zeroes, 2 ones and 1 two

Example 2:
Input: nums = [0, 0, 1, 1, 1]
Output: [0, 0, 1, 1, 1]

Explanation:
The nums array in sorted order has 2 zeroes, 3 ones and zero twos
"""
# Dutch National Flag algorithm (3 pointers: left, mid, right)
# Time: O(n) - a single pass; each step moves mid forward or right back, so at most n steps
# Space: O(1) - sorts in place using only three pointers
def sortZeroOneTwo(nums):
    left = mid = 0
    right = len(nums) - 1

    while(mid <= right): 
        if(nums[mid] == 0):
            nums[left], nums[mid] = nums[mid], nums[left]
            left += 1
            mid += 1
        elif(nums[mid] == 1): mid += 1
        else: 
            nums[right], nums[mid] = nums[mid], nums[right]
            right -= 1
    
    return nums

nums = [1, 0, 2, 1, 0]
print(sortZeroOneTwo(nums))