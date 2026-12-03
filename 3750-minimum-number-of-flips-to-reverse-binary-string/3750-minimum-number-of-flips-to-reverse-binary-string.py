class Solution:
    def minimumFlips(self, n: int) -> int:
        string = bin(n)[2:]

        start, end = 0, len(string) - 1

        count = 0

        while(start<=end):
            if string[start] == string[end]:
                count += 0

            elif string[start] != string[end]:
                count += 1

            start += 1
            end -= 1

        return 2*count