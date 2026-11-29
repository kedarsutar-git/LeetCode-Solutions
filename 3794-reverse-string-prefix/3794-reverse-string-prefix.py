class Solution:
    def reversePrefix(self, s: str, k: int) -> str:
        start, end = 0, k-1
        strnums = list(s)

        while(start<=end):
            strnums[start], strnums[end] = strnums[end], strnums[start]

            start += 1
            end -= 1
        return "".join(strnums)

        

