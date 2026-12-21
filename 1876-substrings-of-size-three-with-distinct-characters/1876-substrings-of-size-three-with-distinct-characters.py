class Solution:
    def countGoodSubstrings(self, s: str) -> int:
        ans = []
        for i in range(len(s)):
            for j in range(1,len(s) + 1):
                if len(s[i:j]) == 3:
                    ans.append(s[i:j])

        count = 0
        for word in ans:
            if len(word) == len(set(word)):
                count += 1

        return count 