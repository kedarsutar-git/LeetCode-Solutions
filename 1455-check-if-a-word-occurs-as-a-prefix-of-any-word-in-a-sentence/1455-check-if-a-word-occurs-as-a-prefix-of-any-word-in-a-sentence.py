class Solution:
    def isPrefixOfWord(self, sentence: str, searchWord: str) -> int:
        ans = sentence.split()
        for word in ans:
            if searchWord == word[0:len(searchWord)]:
                return ans.index(word)+1

        return -1
