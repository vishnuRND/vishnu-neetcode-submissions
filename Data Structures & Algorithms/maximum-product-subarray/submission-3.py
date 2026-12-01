class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        running_product = 1
        holder = [float("-inf") for _ in range(len(nums))]
        for i in range(len(nums)):
            if nums[i] == 0:
                    running_product = 1
                    holder[i] = 0
            else:
                holder[i] = nums[i]*running_product
                running_product = holder[i]
        
        running_product = 1
        for i in range(len(nums)-1, -1,-1):
            if nums[i] == 0:
                running_product = 1
            else:
                curr_running = nums[i] * running_product
                holder[i] = max(holder[i], curr_running)
                running_product = curr_running
                 
        return max(holder)

    
        