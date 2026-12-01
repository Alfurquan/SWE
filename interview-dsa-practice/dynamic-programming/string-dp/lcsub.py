from typing import List

class LongestCommonSubstring:
    def get_lcs(self, word1: str, word2: str) -> int:
        m = len(word1)
        n = len(word2)

        dp: List[List[int]] = [[0 for _ in range(n + 1)] for _ in range(m + 1)]
        max_len = 0
        result: List[str] = []
        max_i = 0

        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if word1[i - 1] == word2[j - 1]:
                    dp[i][j] = 1 + dp[i - 1][j - 1]
                    if dp[i][j] > max_len:
                        max_len = dp[i][j]
                        max_i = i
                else:
                    dp[i][j] = 0

        result = word1[max_i - max_len:max_i]
        print(result)

        return max_len