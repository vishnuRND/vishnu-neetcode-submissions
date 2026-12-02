class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:

        visited = dict()
        def recur(i,prev_i):
            if i == len(nums):
                return 0
            if (i,prev_i) in visited:
                return visited[(i,prev_i)]
            count = recur(i+1, prev_i)
            if prev_i == -1 or nums[prev_i] < nums[i]:
                count = max(count, 1+ recur(i+1, i))
            visited[(i,prev_i)] = count
            return count

        return recur(0,-1)
        