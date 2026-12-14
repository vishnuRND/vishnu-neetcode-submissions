class Solution:
    def minDistance(self, word1: str, word2: str) -> int:

        m = len(word1)
        n = len(word2)

        dp = [0 for _ in range(n+1)]
        curr_dp = [0 for _ in range(n+1)]
        for j in range(n + 1):
            dp[j] = n - j
        for i in range(m-1, -1, -1):
            curr_dp[n] = m-i
            for j in range(n-1, -1, -1):
                if word1[i] == word2[j]:
                    curr_dp[j] = dp[j+1]
                else:
                    curr_dp[j] = 1+ min(dp[j], curr_dp[j+1], dp[j+1])
            dp = curr_dp[:]

        return dp[0]
        
        