from typing import List

class DatacenterMaintainenceWindow:
    def get_max_benefit(self, benefits: List[int]) -> int:
        n = len(benefits)

        if n == 0:
            return 0

        if n == 1:
            return benefits[0]

        if n == 2:
            return max(benefits[0], benefits[1])

        dp: List[int] = [0] * n
        dp[0] = benefits[0]
        dp[1] = max(benefits[0], benefits[1])

        for index in range(2, n):
            dp[index] = max(benefits[index] + dp[index - 2], dp[index - 1])

        return dp[n - 1]