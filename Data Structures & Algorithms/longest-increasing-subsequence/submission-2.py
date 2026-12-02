class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:

        n = len(nums)
        dp = [[0 for _ in range(n+1)] for _ in range(n+1)]
        for i in range(n-1, -1, -1):
            for j in range(i-1, -2, -1):
                count = dp[i+1][j+1]
                if j == -1 or nums[j] < nums[i]:
                    count = max(count, 1+ dp[i+1][i+1])
                dp[i][j+1] = count

        return dp[0][0]
        