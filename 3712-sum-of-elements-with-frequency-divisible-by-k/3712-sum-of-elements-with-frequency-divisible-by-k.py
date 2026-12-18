class Solution:
    def sumDivisibleByK(self, nums: List[int], k: int) -> int:
        frq = {}
        for num in nums:
            if num in frq:
                frq[num] += 1

            else:
                frq[num] = 1
        Sum = 0
        for key,value in frq.items():
            if value%k==0:
                Sum += key*value

        return Sum

