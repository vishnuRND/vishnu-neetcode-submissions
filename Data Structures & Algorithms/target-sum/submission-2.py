class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:

        count = 0
        visited = dict()
        def recur(i, curr_sum):
            if i == len(nums):
                return 1 if curr_sum == 0 else 0
            if (i, curr_sum) in visited:
                return visited[(i, curr_sum)]
            l = recur(i+1, curr_sum-nums[i])
            r = recur(i+1, curr_sum+nums[i])
            visited[(i, curr_sum)] = l+r
            return l+r

        return recur(0, target)

        