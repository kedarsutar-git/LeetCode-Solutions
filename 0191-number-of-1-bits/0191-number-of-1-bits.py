class Solution:
    def hammingWeight(self, n: int) -> int:
        count = 0
        binstr = bin(n)[2:]
        for i in range(len(binstr)):
            if binstr[i] == "1":
                count += 1

        return count

