from typing import List, Dict, Tuple

class RodCutting:
    def get_max_profit(self, lengths: List[int], prices: List[int], total_length: int) -> int:
        mem: Dict[Tuple[int, int], int] = {}
        return self.solve(lengths, prices, len(lengths), total_length, mem)

    def solve(self, lengths: List[int], prices: List[int], n: int, total_length: int, mem: Dict[Tuple[int, int], int]) -> int:
        if total_length == 0:
            return 0

        if n == 0:
            return float('-inf')

        if (n, total_length) in mem:
            return mem[(n, total_length)]

        if lengths[n - 1] <= total_length:
            max_profit = max(prices[n - 1] + self.solve(lengths, prices, n, total_length - lengths[n - 1], mem),
                             self.solve(lengths, prices, n - 1, total_length, mem))
            mem[(n, total_length)] = max_profit

        else:
            mem[(n, total_length)] = self.solve(lengths, prices, n - 1, total_length, mem)

        return mem[(n, total_length)]

    def get_max_profit_iter(self, lengths: List[int], prices: List[int], total_length: int) -> int:
        n = len(lengths)

        dp: List[List[int]] = [[0 for _ in range(total_length + 1)] for _ in range(n + 1)]

        for i in range(1, n + 1):
            for j in range(1, total_length + 1):
                if lengths[i - 1] <= j:
                    dp[i][j] = max(prices[i - 1] + dp[i][j - lengths[i - 1]], dp[i- 1][j])
                else:
                    dp[i][j] = dp[i - 1][j]

        return dp[n][total_length]