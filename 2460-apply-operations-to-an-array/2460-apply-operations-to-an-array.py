class Solution:
    def applyOperations(self, nums: list[int]) -> list[int]:
        
        for i in range(len(nums) -1):
            if nums[i] == nums[i+1]:
                nums[i] = nums[i] * 2
                nums [i+1] = 0

            elif nums[i] != nums[i+1]:
                continue


        j = 0
        for i in range(len(nums)):
            if nums[i] != 0:
                nums[i], nums[j] = nums[j],nums[i]

                j += 1

        return nums
        