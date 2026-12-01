class Solution:
    def removePalindromeSub(self, s: str) -> int:
        if not s:
            return 0

        start = 0
        end = len(s) - 1

        while(start < end):
            if s[start] != s[end]:
                return 2

            start += 1
            end  -= 1
        return 1
        

        
    
        

    