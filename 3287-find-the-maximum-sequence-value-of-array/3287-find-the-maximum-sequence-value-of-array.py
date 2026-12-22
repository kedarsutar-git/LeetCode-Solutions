# class Solution:
#     def maxValue(self, nums: List[int], k: int) -> int:

from typing import List

class Solution:
    """
    LeetCode problem:
        given an integer array `nums` ( 2 ≤ len(nums) ≤ 400, 1 ≤ nums[i] < 2**7 )
        and a positive integer `k` ( 1 ≤ k ≤ len(nums)//2 ),
        return the maximum possible value of a subsequence of size 2*k where

            value = (OR of the first k elements) XOR (OR of the last k elements)

    The algorithm uses two DP tables:
        * dpL[i][c][v] – can we obtain OR = v by picking exactly c numbers
          from the prefix nums[0 … i‑1] ?
        * dpR[i][c][v] – the same idea for the suffix nums[i … n‑1].

    Because every number < 2⁷, the OR can only be in the range [0,127],
    therefore the DP size is modest (≈ 20 MiB) and runs well within the
    limits.
    """

    MAX_OR = 128                     # 2**7

    def maxValue(self, nums: List[int], k: int) -> int:
        n = len(nums)

        # ---------- left DP (prefix) ----------
        # dpL[i][c][v] == True  <=>  there exists a subsequence of length c
        # inside nums[0 … i‑1] whose OR equals v
        dpL = [[[False] * self.MAX_OR for _ in range(k + 1)] for _ in range(n + 1)]
        dpL[0][0][0] = True

        for i in range(n):
            x = nums[i]
            for c in range(k + 1):
                cur = dpL[i][c]
                # skip nums[i]  -> same c, same OR
                nxt_same = dpL[i + 1][c]
                for v in range(self.MAX_OR):
                    if cur[v]:
                        nxt_same[v] = True
                # take nums[i]  -> c+1, OR becomes v|x
                if c + 1 <= k:
                    nxt_take = dpL[i + 1][c + 1]
                    for v in range(self.MAX_OR):
                        if cur[v]:
                            nxt_take[v | x] = True

        # ---------- right DP (suffix) ----------
        # dpR[i][c][v] == True  <=>  there exists a subsequence of length c
        # inside nums[i … n‑1] whose OR equals v
        dpR = [[[False] * self.MAX_OR for _ in range(k + 1)] for _ in range(n + 1)]
        dpR[n][0][0] = True

        for i in range(n - 1, -1, -1):
            x = nums[i]
            for c in range(k + 1):
                cur = dpR[i + 1][c]
                # skip nums[i]
                nxt_same = dpR[i][c]
                for v in range(self.MAX_OR):
                    if cur[v]:
                        nxt_same[v] = True
                # take nums[i]
                if c + 1 <= k:
                    nxt_take = dpR[i][c + 1]
                    for v in range(self.MAX_OR):
                        if cur[v]:
                            nxt_take[v | x] = True

        # ---------- combine both halves ----------
        answer = 0
        for split in range(n + 1):                     # split point between prefix & suffix
            left = dpL[split][k]
            right = dpR[split][k]

            # collect only reachable OR values (tiny optimisation)
            left_vals = [v for v in range(self.MAX_OR) if left[v]]
            right_vals = [v for v in range(self.MAX_OR) if right[v]]

            for a in left_vals:
                for b in right_vals:
                    cur = a ^ b
                    if cur > answer:
                        answer = cur

        return answer