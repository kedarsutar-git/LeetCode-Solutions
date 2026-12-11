class Solution:
    def frequencySort(self, nums: list[int]) -> list[int]:
        frq = {}
        for  num in nums:
            if num in frq:
                frq[num] += 1

            else:
                frq[num] = 1

        ans = []
        for key, value in frq.items():
            ans.append((key, value))

        ans.sort(key=lambda x: (x[1], -x[0]))
        res = []
        for key, value in ans:
            res.extend([key] * value)
        return res

        