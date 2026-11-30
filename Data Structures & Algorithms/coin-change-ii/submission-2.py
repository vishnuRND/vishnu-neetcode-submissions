class Solution:
    def change(self, amount: int, coins: List[int]) -> int:

        n = len(coins)
  
        prev = [0 for _ in range(amount+1) ]  
        prev[0] = 1 

        for i in range(1, n+1):
            curr = [0 for _ in range(amount+1) ]   
            curr[0] = 1
            for j in range(1, amount+1):
                c = coins[i-1]
                curr[j] = prev[j]
                if j >= c:
                    curr[j]+= curr[j-c]
            prev = curr

        return prev[amount]
        