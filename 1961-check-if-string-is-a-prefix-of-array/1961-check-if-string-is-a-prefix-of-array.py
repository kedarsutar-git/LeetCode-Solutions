class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        string = ""
        for word in words:
            string += word

            if string == s:
                return True 

            if len(string) > len(s):
                return False
                

        return False


        