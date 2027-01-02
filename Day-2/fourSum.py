"""
Given an integer array nums and an integer target. Return all quadruplets [nums[a], nums[b], nums[c], nums[d]] such that:
a, b, c, d are all distinct valid indices of nums.
nums[a] + nums[b] + nums[c] + nums[d] == target.
Notice that the solution set must not contain duplicate quadruplets. One element can be a part of multiple quadruplets. The output and the quadruplets can be returned in any order.

Example 1:
Input: nums = [1, -2, 3, 5, 7, 9], target = 7
Output: [[-2, 1, 3, 5]]

Explanation:
nums[1] + nums[0] + nums[2] + nums[3] = 7

Example 2:
Input: nums = [7, -7, 1, 2, 14, 3], target = 9
Output: []

Explanation:
No quadruplets are present which add upto 9
"""
def fourSum(nums, target):
    ans = []
    seen = set()
    n = len(nums)
    for i in range(n):
        for j in range(i+1, n):
            for k in range(j+1, n):
                for l in range(k+1, n):
                    if(nums[i] + nums[j] + nums[k] + nums[l] == target):
                        validValue = tuple(sorted([nums[i], nums[j], nums[k], nums[l]]))
                        if validValue not in seen:
                            seen.add(validValue)
                            ans.append(list(validValue))
    return ans

def fourSum_BETTER(nums, target):
    seen = set()
    n = len(nums)
    for i in range(n):
        for j in range(i+1, n):
            lookupValue = set()
            for k in range(j+1, n):
                fourth = target - (nums[i] + nums[j] + nums[k])
                if fourth in lookupValue:
                    validValue = tuple(sorted([nums[i], nums[j], nums[k], fourth]))
                    seen.add(validValue)
                lookupValue.add(nums[k])

    return [list(t) for t in seen]

def fourSum_OPTIMAL(nums, target): 
    nums.sort()
    n = len(nums)
    ans = []

    for i in range(n - 3):
        if i > 0 and nums[i] == nums[i-1]: continue
        for j in range(i+1, n - 2):
            if j > i + 1 and nums[j] == nums[j-1]: continue 

            k = j + 1
            l = n - 1

            while k < l: 
                sumA = nums[i] + nums[j] + nums[k] + nums[l]
                if sumA == target: 
                    ans.append([nums[i], nums[j], nums[k], nums[l]])
                    k += 1
                    l -= 1

                    while k < l and nums[k] == nums[k-1]: k += 1
                    while k < l and nums[l] == nums[l-1]: l -= 1
                elif sumA < target: k += 1
                else: 
                    l -= 1

    return ans

nums = [1, -2, 3, 5, 7, 9]
target = 7
print(fourSum_OPTIMAL(nums, target))