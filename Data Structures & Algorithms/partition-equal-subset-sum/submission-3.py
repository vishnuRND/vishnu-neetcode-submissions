class Solution:
    def canPartition(self, nums: List[int]) -> bool:

        total = sum(nums)
        if total % 2 != 0:
            return False
        visited = dict()
        def recur(index, curr_total):
            if index == len(nums):
                return  curr_total == (total//2)
            if (index, curr_total) in visited:
                return visited[(index, curr_total)]
            if curr_total > (total //2) :
                return False
            visited[(index, curr_total)] =  recur(index+1, curr_total) or recur(index+1, curr_total + nums[index])
            return visited[(index, curr_total)]

        return recur(0, 0)
           
        