class Solution:
    def reversePrefix(self, word: str, ch: str) -> str:
        wordnums = list(word)
        if ch not in wordnums:
            return word

        end = wordnums.index(ch)
        start = 0

        while(start<=end):
            wordnums[start], wordnums[end] = wordnums[end], wordnums[start]

            start += 1

            end -= 1

        return "".join(wordnums)


        


        
