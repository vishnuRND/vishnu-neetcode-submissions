class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:

        coins.sort()
        n = len(coins)
        dp = [[float('inf') for _ in range(amount+1)] for _ in range(n+1)]

        for i in range(n+1):
            dp[i][0] = 0

        for i in range(1,n+1):
            for j in range(1, amount+1):
                c = coins[i-1]
                dp[i][j] = min(dp[i][j],dp[i-1][j])
                if j >= c:
                    dp[i][j] = min(dp[i][j], 1+dp[i][j-c])

        return dp[n][amount] if dp[n][amount] != float("inf") else -1
        