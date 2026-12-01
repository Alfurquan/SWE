from typing import List

class MinimumSubsetSumDifference:
    def get_min_diff(self, nums: List[int]) -> int:
        if not nums:
            return 0

        total_sum = sum(nums)
        n = len(nums)

        dp: List[List[bool]] = [[False for _ in range(total_sum + 1)] for _ in range(n + 1)]

        for i in range(n + 1):
            dp[i][0] = True

        for i in range(1, n + 1):
            for j in range(1, total_sum + 1):
                if nums[i - 1] <= j:
                    dp[i][j] = dp[i - 1][j] or dp[i - 1][j - nums[i - 1]]
                else:
                    dp[i][j] = dp[i - 1][j]

        min_diff = float('inf')
        for sum_val in range(0, total_sum // 2 + 1):
            if dp[n][sum_val]:
                current_diff = total_sum - 2 * sum_val
                min_diff = min(min_diff, current_diff)

        return min_diff

    def get_min_diff_1d(self, nums: List[int]) -> int:
        if not nums:
            return 0

        total_sum = sum(nums)
        n = len(nums)

        dp: List[bool] = [False for _ in range(total_sum + 1)]

        dp[0] = True

        for i in range(n):
            for j in range(total_sum, -1, -1):
                if nums[i] <= j:
                    dp[j] = dp[j] or dp[j - nums[i]]

        min_diff = float('inf')
        for sum_val in range(0, total_sum // 2 + 1):
            if dp[sum_val]:
                current_diff = total_sum - 2 * sum_val
                min_diff = min(min_diff, current_diff)

        return min_diff