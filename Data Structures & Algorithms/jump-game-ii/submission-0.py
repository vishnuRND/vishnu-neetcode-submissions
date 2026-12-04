class Solution:
    def jump(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [n+1 for _ in range(n)]
        dp[n-1] = 0
        for i in range(n-2, -1, -1):
            if nums[i] == 0:
                continue
            end = min(i+nums[i], n-1)
            for j in range(i+1, end+1):
                dp[i] = min(dp[i], 1+dp[j])
        return dp[0]
        