class Solution:
    def shortestToChar(self, s: str, c: str) -> list[int]:
        ans = [0]*len(s)
        pre = -len(s)
        for i in range(len(s)):
            if s[i] == c:
                pre = i

            ans[i] = abs(i - pre)

        next_occurrence = 2 * len(s)
        for i in range(len(s)-1,-1,-1):
            if s[i] == c:
                next_occurrence = i

            ans[i] = min(ans[i], abs(i - next_occurrence))

        return ans 

    