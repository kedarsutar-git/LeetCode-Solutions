class Solution:
    def hasAlternatingBits(self, n: int) -> bool:
        binnum = bin(n)[2:]
        strnum = str(binnum)
        for i in range(1,len(strnum)):
            if strnum[i-1] == strnum[i]:
                return False

        return True
        