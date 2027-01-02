class Solution:
    def removeDigit(self, number: str, digit: str) -> str:
        ans = []
        for i in range(len(number)):
            if number[i] == digit:
                temp = number[:i] + number[i+1:]
                ans.append(int(temp))

      
        Max = ans[0]
        for i in range(1,len(ans)):
            if Max < ans[i]:
                Max = ans[i]

        return str(Max)

       
            