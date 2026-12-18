class Solution:
    def findDuplicates(self, nums: list[int]) -> list[int]:
        frq = {}
        for num in nums:
            if num in frq:
                frq[num] += 1

            else:
                frq[num] = 1
        ans = []
        for key,value in frq.items():
            if value == 2:
                ans.append(key)

        return ans
