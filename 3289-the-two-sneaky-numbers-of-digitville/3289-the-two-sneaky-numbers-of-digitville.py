class Solution:
    def getSneakyNumbers(self, nums: List[int]) -> List[int]:
        frq = {}
        for num in nums:
            if num in frq:
                frq[num] += 1

            else:
                frq[num] = 1

        ans = []
        for key,value in frq.items():
            if value >=2:
                ans.append(key)

        ans.sort()
        return ans 

