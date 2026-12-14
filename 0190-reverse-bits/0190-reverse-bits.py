class Solution:
    def reverseBits(self, n: int) -> int:
        binnum = bin(n)[2:].zfill(32)
        reversedBin = binnum[::-1]

        return int(reversedBin,2)
        