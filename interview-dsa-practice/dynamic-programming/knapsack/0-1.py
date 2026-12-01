from typing import List, Dict, Tuple

class Knapsack:
    def get_max_value_recursion(self, values: List[int], weights: List[int], weight: int) -> int:
        n = len(weights)

        return self.get_max_value_rec(values, weights, weight, n)

    def get_max_value_memoization(self, values: List[int], weights: List[int], weight: int) -> int:
        n = len(weights)
        mem: Dict[Tuple[int, int], int] = {}

        return self.get_max_value_mem(values, weights, weight, n, mem)

    def get_max_value_rec(self, values: List[int], weights: List[int], weight: int, n: int) -> int:
        if weight == 0 or n == 0:
            return 0

        if weights[n - 1] <= weight:
            return max(values[n - 1] + self.get_max_value_rec(values, weights, weight - weights[n - 1], n - 1),
                    self.get_max_value_rec(values, weights, weight, n - 1))

        return self.get_max_value_rec(values, weights, weight, n - 1)

    def get_max_value_mem(self, values: List[int], weights: List[int], weight: int, n: int, mem: Dict[Tuple[int, int], int]) -> int:
        if weight == 0 or n == 0:
            return 0

        if (n, weight) in mem:
            return mem[(n, weight)]

        if weights[n - 1] <= weight:
            mem[(n, weight)] = max(values[n - 1] + self.get_max_value_mem(values, weights, weight - weights[n - 1], n - 1, mem),
                    self.get_max_value_mem(values, weights, weight, n - 1, mem))
        else:
            mem[(n, weight)] = self.get_max_value_mem(values, weights, weight, n - 1, mem)

        return mem[(n, weight)]

    def get_max_value_iter(self, values: List[int], weights: List[int], weight: int) -> int:
        n = len(values)

        dp: List[List[int]] = [[0 for _ in range(weight + 1)] for _ in range(n + 1)]

        dp[0][0] = 0

        for i in range(1, n + 1):
            for j in range(1, weight + 1):
                if weights[i - 1] <= j:
                    dp[i][j] = max(dp[i - 1][j], values[i - 1] + dp[i - 1][j - weights[i - 1]])
                else:
                    dp[i][j] = dp[i - 1][j]

        return dp[n][weight]

    def get_max_value_iter_1d(self, values: List[int], weights: List[int], weight: int) -> int:
        n = len(values)

        dp: List[int] = [0 for _ in range(weight + 1)]

        for i in range(n):
            for j in range(weight, -1, -1):
                dp[j] = max(dp[j], values[i] + dp[j - weights[i]])

        return dp[weight]