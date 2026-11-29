class Solution:
    def __init__(self):
        self.averages = []

    def minimumAverage(self, nums: List[int]) -> float:
       
        while len(nums) > 0:
            minElement = min(nums)
            maxElement = max(nums)
            nums.remove(minElement)
            nums.remove(maxElement)
            average = (minElement + maxElement) / 2
            self.averages.append(average)

        return min(self.averages)