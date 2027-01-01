"""
Majority Element-II
Given an integer array nums of size n. Return all elements which appear more than n/3 times in the array. The output can be returned in any order.

Example 1:
Input: nums = [1, 2, 1, 1, 3, 2]
Output: [1]

Explanation:

Here, n / 3 = 6 / 3 = 2.
Therefore the elements appearing 3 or more times is : [1]

Example 2:
Input: nums = [1, 2, 1, 1, 3, 2, 2]
Output: [1, 2]

Explanation:

Here, n / 3 = 7 / 3 = 2.
Therefore the elements appearing 3 or more times is : [1, 2]

The core logic lies with the fact that in an array there can only exists two element which are greater than n/3
"""
import math

# Time: O(n^2) - nested loops, about n^2/2 comparisons in the worst case
# Space: O(1)
def majority_element_BRUTE(nums):
    n = len(nums)
    ans = []
    for i in range(n):
        if(len(ans) == 0 or ans[0] != nums[i]):
            count = 0
            for j in range(i,n):
                if(nums[i] == nums[j]): count += 1

            if(count > n // 3): ans.append(nums[i])

        if(len(ans) == 2): break

    return ans

# Time: O(n) on average - a single pass that counts and checks as it goes, stopping early once 2 answers are found
#       (dict ops are O(1) on average; `not in ans` is O(1) since ans holds at most 2 items)
#       O(n^2) in the worst case - if many keys hash-collide, each dict op degrades to O(n) (very rare in practice)
# Space: O(k), k = number of distinct values -> O(n) in the worst case
def majority_element_BETTER(nums):
    n = len(nums)
    ans = []
    seen = {}
    for i in range(n):
        if len(ans) == 2: break
        seen[nums[i]] = seen.get(nums[i], 0) + 1
        if seen.get(nums[i], 0) >  n // 3 and nums[i] not in ans: ans.append(nums[i])
        

    # to avoid this loop we can do one thing
    # for key in seen.keys():
    #     if(seen[key] > n // 3): ans.append(key)

    return ans

# Moore Voting Algorithm
# Time: O(n) - three passes (one voting pass, then one counting pass per candidate), about 3n steps
# Space: O(1)
def majority_element_BEST(nums):
    n = len(nums)
    count = 0
    ele = ele1 = math.inf
    count1 = 0
    ans = []
    for i in range(n):
        if count == 0 and nums[i] != ele1:
            ele = nums[i]
            count = 1
        elif count1 == 0 and nums[i] != ele:
            ele1 = nums[i]
            count1 = 1
        elif nums[i] == ele: count += 1
        elif nums[i] == ele1: count1 += 1
        else: 
            count -= 1
            count1 -= 1

    maxCount = 0
    for i in range(len(nums)):
        if(nums[i] == ele): maxCount += 1

    if(maxCount > n // 3): ans.append(ele)

    maxCount = 0
    for i in range(len(nums)):
        if(nums[i] == ele1): maxCount += 1

    if(maxCount > n // 3): ans.append(ele1)

    return ans

nums = [1, 2, 1, 1, 3, 2, 2]
print(majority_element_BEST(nums))