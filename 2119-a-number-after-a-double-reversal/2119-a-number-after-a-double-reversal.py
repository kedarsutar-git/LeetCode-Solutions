class Solution:
    def isSameAfterReversals(self, num: int) -> bool:
        if str(num)[-1] == 0:
            return False

        reversed_num1 = int(str(num)[::-1])
        
        reversed_num2 = int(str(reversed_num1)[::-1])
  
        if num == reversed_num2:
            return True

        return False