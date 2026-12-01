from typing import List

class MaximumSumIncreasingSubsequence:
    def get_msis(self, nums: List[int]) -> int:
        n = len(nums)

        msis: List[int] = [nums[i] for i in range(n)]
        max_val = 0

        for i in range(1, n):
            for j in range(0, i):
                if nums[i] > nums[j] and msis[i] < nums[i] + msis[j]:
                    msis[i] = nums[i] + msis[j]


        for i in range(n):
            max_val = max(max_val, msis[i])
        
        return max_val