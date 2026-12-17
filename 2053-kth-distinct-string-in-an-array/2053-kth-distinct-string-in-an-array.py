class Solution:
    def kthDistinct(self, nums: list[str], k: int) -> str:
        frq = {}
        for char in nums:
            if char in frq:
                frq[char] += 1

            else:
                frq[char] = 1

        unique = []
        for key,value in frq.items():
            if value == 1:
                unique.append(key)

        count = 0
        for i in range(len(unique)):
            count += 1
            if count == k:
                return unique[i]

        return ""


