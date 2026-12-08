class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        
        uniquenums = list(set(nums))
        for i in range(len(uniquenums)):
            if int(str(uniquenums[i])[::-1]) not in uniquenums:
                return uniquenums[i]

        return -1
