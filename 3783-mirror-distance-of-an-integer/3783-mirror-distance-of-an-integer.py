class Solution:
    def mirrorDistance(self, n: int) -> int:
        reverseint = int(str(n)[::-1])

        return abs(n - reverseint)