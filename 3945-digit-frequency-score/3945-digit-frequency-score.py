class Solution:
    def digitFrequencyScore(self, n: int) -> int:
        strnum = str(n)
        frq = {}
        for char in strnum:
            if char in frq:
                frq[char] += 1

            else:
                frq[char] = 1

        score = 0
        for key,val in frq.items():
            score += int(key)*int(val)

        return score