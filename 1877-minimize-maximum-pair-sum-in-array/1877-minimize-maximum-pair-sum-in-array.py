class Solution:
    def minPairSum(self, nums: List[int]) -> int:
        nums.sort()
        pairsum = []
        start, end = 0, len(nums)-1

        while(start<end):
            pairsum.append(nums[start]+nums[end])

            start += 1
            end -= 1
        return max(pairsum)