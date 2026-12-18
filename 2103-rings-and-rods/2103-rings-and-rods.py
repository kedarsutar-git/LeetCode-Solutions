class Solution:
    def countPoints(self, nums: str) -> int:
        zero,one,two,three,four,five,six,seven,eight,nine = [],[],[],[],[],[],[],[],[],[]

        i,j = 0,1
        while(j<len(nums)):
            if nums[i] in ("R","G","B")  and nums[j] == "0":
                zero.append(nums[i])

                i += 2
                j += 2

            elif nums[i] in ("R","G","B") and nums[j] == "1":
                one.append(nums[i])
                
                i += 2
                j += 2

            elif nums[i] in ("R","G","B") and nums[j] == "2":
                two.append(nums[i])
                
                i += 2
                j += 2

            elif nums[i] in ("R","G","B") and nums[j] == "3":
                three.append(nums[i])
                
                i += 2
                j += 2

            elif nums[i] in ("R","G","B") and nums[j] == "4":
                four.append(nums[i])
                
                i += 2
                j += 2

            elif nums[i] in ("R","G","B") and nums[j] == "5":
                five.append(nums[i])
                
                i += 2
                j += 2
            elif nums[i] in ("R","G","B") and nums[j] == "6":
                six.append(nums[i])
                
                i += 2
                j += 2
            elif nums[i] in ("R","G","B") and nums[j] == "7":
                seven.append(nums[i])
                
                i += 2
                j += 2
            elif nums[i] in ("R","G","B") and nums[j] == "8":
                eight.append(nums[i])
                
                i += 2
                j += 2
            elif nums[i] in ("R","G","B") and nums[j] == "9":
                nine.append(nums[i])
                
                i += 2
                j += 2

        rods = [zero,one,two,three,four,five,six,seven,eight,nine]
        count = 0
        for rod in rods:
            if "R" in rod and "G" in rod and "B" in rod:
                count += 1

        return count
