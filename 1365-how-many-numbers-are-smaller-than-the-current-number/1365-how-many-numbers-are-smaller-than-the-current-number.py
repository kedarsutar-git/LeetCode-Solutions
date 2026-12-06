class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        count = 0
        ans = []
        
        for i in range(len(nums)):
            for j in range(len(nums)):
                if nums[j]<nums[i] and j!=i:
                    count += 1
            ans.append(count)
            count = 0
            
        return ans
