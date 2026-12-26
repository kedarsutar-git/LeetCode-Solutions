class Solution:
    def rangeSum(self, nums: list[int], n: int, left: int, right: int) -> int:
        ans = []
        for i in range(len(nums)):
            for j in range(1,len(nums)+1):
                ans.append(sum(nums[i:j]))

        sortedans = sorted([x for x in ans if x != 0])


        Sum = 0 
        for i in range(left,right+1):
            Sum += sortedans[i-1]

        return Sum % (10**9 + 7)
