class Solution:
    def pivotArray(self, nums: list[int], pivot: int) -> list[int]:
        lesspivot = []
        greaterpivot = []
        equalpivot = []

        for i in range(len(nums)):
            if nums[i] < pivot:
                lesspivot.append(nums[i])
                
            elif nums[i] == pivot:
                equalpivot.append(nums[i])

            else:
                greaterpivot.append(nums[i])


        


        return lesspivot + equalpivot + greaterpivot

