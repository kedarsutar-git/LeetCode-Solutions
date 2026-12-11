class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        nums = []
        res = []
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                nums.append(grid[i][j])
        nums.sort()
        # find the repeated number 
        for i in range(1,len(nums)):
            if nums[i-1] == nums[i]:
                res.append(nums[i])


        # find the missing number 

        uniquenum = set(nums)
        n = len(nums)

        Total_sum = n * (n + 1)//2
        Actual_sum = sum(uniquenum)

        res.append(Total_sum - Actual_sum)

        return res
