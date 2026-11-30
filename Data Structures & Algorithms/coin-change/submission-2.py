class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:

        coins.sort()
        n = len(coins)
        prev = [float('inf') for _ in range(amount+1)] 
        prev[0] = 0

        for i in range(1,n+1):
            curr = [float('inf') for _ in range(amount+1)] 
            curr[0] = 0
            for j in range(1, amount+1):
                c = coins[i-1]
                curr[j] = min(curr[j],prev[j])
                if j >= c:
                    curr[j] = min(curr[j],1+curr[j-c])
            prev = curr

        return prev[amount] if prev[amount] != float("inf") else -1
        