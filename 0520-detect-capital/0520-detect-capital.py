class Solution:
    def detectCapitalUse(self, word: str) -> bool:
        capitalcount = 0
        smallcount = 0

        for char in word:
            if char>="A" and char<="Z":
                capitalcount += 1

            if char>="a" and char<="z":
                smallcount += 1

        if capitalcount == len(word):  
                return True

        if smallcount == len(word):
            return True

        if word[0]>="A" and word[0]<="Z" and smallcount == len(word) - 1 and capitalcount == 1:
            return True 

        return False


        

