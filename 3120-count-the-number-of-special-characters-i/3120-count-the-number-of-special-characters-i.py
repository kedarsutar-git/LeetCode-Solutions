# class Solution:
#     def numberOfSpecialChars(self, word: str) -> int:
#         smallSet =  set()
#         capitalSet = set()
#         smallchar = "abcdefghijklmnopqrstuvwxyz"

#         for char in word:
#             if char in smallchar:
#                 smallSet.add(char)

#             else:
#                 capitalSet.add(char)
#         count = 0

#         for small in smallSet:
#             if small.upper() in capitalSet:
#                 count += 1

#         return count



class Solution:
    def numberOfSpecialChars(self, word: str) -> int:

        smallSet =  set()
        capitalSet = set()
        
        for char in word:
            if char >="a" and char<="z":
                smallSet.add(char)

            else:
                capitalSet.add(char)

        count = 0

        for small in smallSet:
            if small.upper() in capitalSet:
                count += 1

        return count