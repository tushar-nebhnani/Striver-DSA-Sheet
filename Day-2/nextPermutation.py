"""
A permutation of an array of integers is an arrangement of its members into a sequence or linear order.
For example, for arr = [1,2,3], the following are all the permutations of arr:
[1,2,3], [1,3,2], [2,1,3], [2,3,1], [3,1,2], [3,2,1].

The next permutation of an array of integers is the next lexicographically greater permutation of its integers.
More formally, if all the permutations of the array are sorted in lexicographical order, then the next permutation of that array is the permutation that follows it in the sorted order.
If such arrangement is not possible (i.e., the array is the last permutation), then rearrange it to the lowest possible order (i.e., sorted in ascending order).
The input array may contain duplicate elements. You must rearrange the numbers in-place and use only constant extra memory.

Example 1:
Input: nums = [1,2,3]
Output: [1,3,2]

Explanation:
The next permutation of [1,2,3] is [1,3,2].

Example 2:
Input: nums = [3,2,1]
Output: [1,2,3]

Explanation:
[3,2,1] is the last permutation. So we return the first: [1,2,3].
"""
def nextPermutation(nums):
    # JOb 1: Find the break point
    n = len(nums)
    idx = -1
    for i in range(n - 2, -1, -1):
        if(nums[i] < nums[i+1]):
            idx = i
            break

    # Job 2: Find the greater smallest element
    if idx != -1:
        for j in range(n - 1, idx, -1):
            if nums[j] > nums[idx]:
                nums[idx], nums[j] = nums[j], nums[idx]
                break

    # Job 3: reverse the suffix after the pivot
    left, right = idx + 1, n - 1
    while left < right:
        nums[left], nums[right] = nums[right], nums[left]
        left += 1
        right -= 1

    return nums


nums = [1,2,3]
print(nextPermutation(nums))