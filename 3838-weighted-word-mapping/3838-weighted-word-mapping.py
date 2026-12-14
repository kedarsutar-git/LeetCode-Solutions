class Solution:
    def mapWordWeights(self, words: List[str], weights: List[int]) -> str:
        ans = ""
        for word in words:
            weight = 0
            for char in word:
                weight += weights[ord(char) - ord('a')]
            mapped_char = chr(ord('z') - (weight % 26))
            ans += mapped_char

        return ans
        