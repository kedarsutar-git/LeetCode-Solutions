class Solution:
    def secondHighest(self, s: str) -> int:
        ans = []
        for i in range(len(s)):
            if s[i] >= "a" and s[i] <="z":
                continue

            else:
                ans.append(int(s[i]))

        if len(ans) == 0 or len(set(ans))==1:
            return -1
        

        Max = max(ans)
        secondMax = float("-inf")
        for j in range(len(ans)):
            if Max > ans[j]:
                secondMax = max(ans[j],secondMax)

        return secondMax

       



