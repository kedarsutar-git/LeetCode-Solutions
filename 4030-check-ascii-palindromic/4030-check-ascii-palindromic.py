class Solution:
    def isPalindromic(self, s: str) -> bool:
        eight_bit = ""
        for i in range(len(s)):
            ass = ord(s[i])
            eight_bit  += bin(ass)[2:].zfill(8)

        i = 0
        j = len(eight_bit) - 1

        while(i<=j):
            if eight_bit[i] != eight_bit[j]:
                return False

            i += 1
            j -= 1

        return True

        
