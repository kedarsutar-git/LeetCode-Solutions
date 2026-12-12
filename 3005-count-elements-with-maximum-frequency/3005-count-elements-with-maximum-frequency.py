class Solution:
    def maxFrequencyElements(self, nums: List[int]) -> int:
        frq = {}
        for num in nums:
            if num in frq:
                frq[num] += 1

            else:
                frq[num] = 1
        Max = float("-inf")

        for value in frq.values():
            Max = max(Max,value)

        Sum = 0
        for value in frq.values():
            if value == Max:
                Sum += value

        return Sum