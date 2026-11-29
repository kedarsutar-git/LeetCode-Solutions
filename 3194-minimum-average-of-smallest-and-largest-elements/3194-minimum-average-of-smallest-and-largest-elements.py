class Solution:
    def minimumAverage(self, nums: List[int]) -> float:
        nums.sort()
        start = 0 
        end = len(nums) - 1

        avgarr = []
        while(start < end):
            MinElement = nums[start]
            MaxElement = nums[end]

            avg = (MinElement + MaxElement)/2

            avgarr.append(avg)

            start += 1
            end -= 1

        return min(avgarr)


    # def __init__(self):
    #     self.averages = []

    # def minimumAverage(self, nums: List[int]) -> float:
       
    #     while len(nums) > 0:
    #         minElement = min(nums)
    #         maxElement = max(nums)
    #         nums.remove(minElement)
    #         nums.remove(maxElement)
    #         average = (minElement + maxElement) / 2
    #         self.averages.append(average)

    #     return min(self.averages)

