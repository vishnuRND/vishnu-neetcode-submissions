class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        running_product = 1
        holder = [0 for _ in range(len(nums))]
        for i in range(len(nums)):
                holder[i] = nums[i]*(running_product if running_product!=0 else 1)
                running_product = holder[i]
        
        running_product = 1
        for i in range(len(nums)-1, -1,-1):
                curr_running = nums[i] * (running_product if running_product!=0 else 1)
                holder[i] = max(holder[i], curr_running)
                running_product = curr_running
                 
        return max(holder)

    
        