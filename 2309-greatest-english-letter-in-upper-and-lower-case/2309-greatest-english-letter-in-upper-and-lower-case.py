class Solution:
    def greatestLetter(self, s: str) -> str:
        capitalchar = set()
        smallchar = set()

        for char in s:
            if char>="A" and char<="Z":
                capitalchar.add(char)

            else:
                smallchar.add(char)

        sortedcapital = sorted(capitalchar,reverse = True)

        ans = ""
        for word in sortedcapital:
            if word.lower() in smallchar:
                ans += word
                break

        return ans 