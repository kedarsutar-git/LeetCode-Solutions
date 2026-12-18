# class Solution:
#     def countDistinctIntegers(self, nums: list[int]) -> int:
#         ans = nums.copy()
#         for i in range(len(nums)):
#             ans.append(int(str(nums[i])[::-1]))

#         return len(set(ans))
        

# Using Hash
class Solution:
    def countDistinctIntegers(self, nums: list[int]) -> int:
        ans = nums.copy()
        for i in range(len(nums)):
            ans.append(int(str(nums[i])[::-1]))

        frq = {}
        for num in ans:
            if num in frq:
                frq[num] += 1
            else:
                frq[num] = 1
                
        count = 0
        for value in frq.values():
            if value>=1:
                count += 1

        return count 