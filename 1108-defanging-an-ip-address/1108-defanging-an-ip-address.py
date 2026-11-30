class Solution:
    def defangIPaddr(self, address: str) -> str:
        s = ""
        for i in range(len(address)):
            if address[i] != ".":
                s += address[i]
            if address[i] == ".":
                s += "[.]"

        return s

