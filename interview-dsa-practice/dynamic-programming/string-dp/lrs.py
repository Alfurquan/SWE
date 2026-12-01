from typing import List

class LongestRepeatingSubsequence:
    def get_lrs(self, word: str) -> str:
        word2 = word
        m = len(word)

        dp: List[List[int]] = [[0 for _ in range(m + 1)] for _ in range(m + 1)]

        for i in range(1, m + 1):
            for j in range(1, m + 1):
                if word[i - 1] == word2[j - 1] and i != j:
                    dp[i][j] = 1 + dp[i - 1][j - 1]
                else:
                    dp[i][j] = max(dp[i][j - 1], dp[i - 1][j])

        i = m
        j = m
        result: List[str] = []

        while i > 0 and j > 0:
            if word[i - 1] == word2[j - 1] and i != j:
                result.append(word[i - 1])
                j -= 1
                i -= 1
            elif dp[i - 1][j] > dp[i][j - 1]:
                i -= 1
            else:
                j -= 1

        return "".join(reversed(result))