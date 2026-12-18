class Solution:
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:
        ans1 = list(set(nums1) - set(nums2))
        ans2 = list(set(nums2) - set(nums1))

        column = []
        column.append(ans1)
        column.append(ans2)

        return column