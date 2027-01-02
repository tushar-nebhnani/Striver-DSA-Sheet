"""
Given an integer array nums. Return all triplets such that:
i != j, i != k, and j != k
nums[i] + nums[j] + nums[k] == 0.
Notice that the solution set must not contain duplicate triplets. One element can be a part of multiple triplets. The output and the triplets can be returned in any order.

Example 1:
Input: nums = [2, -2, 0, 3, -3, 5]
Output: [[-2, 0, 2], [-3, -2, 5], [-3, 0, 3]]

Explanation:
nums[1] + nums[2] + nums[0] = 0
nums[4] + nums[1] + nums[5] = 0
nums[4] + nums[2] + nums[3] = 0

Example 2:
Input: nums = [2, -1, -1, 3, -1]
Output: [[-1, -1, 2]]

Explanation:
nums[1] + nums[2] + nums[0] = 0
Note that we have used two -1s as they are separate elements with different indexes
But we have not used the -1 at index 4 as that would create a duplicate triplet
"""
def threeSum_BRUTE(nums):
    ans = []
    seen = set()
    n = len(nums)
    for i in range(n):
        for j in range(i+1, n):
            for k in range(j+1, n):
                if((i == j) or (i == k) or (j == k)): continue 
                # set can only hold immutable objects
                if(nums[i] + nums[j] + nums[k] == 0): 
                    validValue = tuple(sorted([nums[i], nums[j], nums[k]]))
                    if validValue not in seen:
                        seen.add(validValue)
                        ans.append(list(validValue))
    return ans

# Converting three sum into two sum like situation
def threeSum_BETTER(nums):
    seen = set()
    for i in range(len(nums)): 
        lookupValue = set()
        for j in range(i+1, len(nums)):
            third = -(nums[i] + nums[j])
            if third in lookupValue: 
                validValue = tuple(sorted([nums[i], nums[j], third]))
                seen.add(validValue)
            lookupValue.add(nums[j])

    return [list(t) for t in seen]

# Sort + two pointers: O(n^2) time, O(1) extra space (ignoring output / sort)
def threeSum_OPTIMAL(nums):
    nums = sorted(nums)
    n = len(nums)
    ans = []

    for i in range(n):
        # skip duplicate values for the first element
        if i > 0 and nums[i] == nums[i-1]: continue
        # smallest element is positive -> no more triplets can sum to 0
        if nums[i] > 0: break

        j = i + 1
        k = n - 1
        while j < k:
            total = nums[i] + nums[j] + nums[k]
            if total < 0:
                j += 1
            elif total > 0:
                k -= 1
            else:
                ans.append([nums[i], nums[j], nums[k]])
                j += 1
                k -= 1
                # skip duplicate values for the second and third elements
                while j < k and nums[j] == nums[j-1]: j += 1
                while j < k and nums[k] == nums[k+1]: k -= 1

    return ans


nums = [2, -2, 0, 3, -3, 5]
print(threeSum_OPTIMAL(nums))