class Solution:
    def isPowerOfThree(self, n: int) -> bool:
        start = 0 
        end = n.bit_length()

        if n == 0:
            return False

        if n == -1:
            return False

        while(start<=end):
            mid  = start + (end-start)//2
            if 3**mid ==n:
                return True

            elif 3**mid >n:
                end = mid - 1

            elif 3**mid <n:
                start = mid + 1

        return False



