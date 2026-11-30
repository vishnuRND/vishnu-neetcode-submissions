class Solution:
    def canJump(self, nums: List[int]) -> bool:

        n = len(nums)
        dp = {}
        def recur(index):
            if index in dp:
                return dp[index]
            if index == len(nums)-1:
                return True
            if nums[index] == 0:
                return False

            end = min(len(nums), index+nums[index]+1)
            for i in range(index+1, end):
                    isreachable = recur(i)
                    if isreachable:
                        dp[index] = True
                        return True
            dp[index] = False
            return False

        return recur(0)

        