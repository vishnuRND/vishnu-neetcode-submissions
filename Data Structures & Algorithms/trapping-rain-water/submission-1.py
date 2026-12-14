class Solution:
    def trap(self, height: List[int]) -> int:
        stack = list()
        capacity = 0
        for index, h in enumerate(height):
            greatest_till_now = 0
            while stack and height[stack[-1]] <= h:
                last_index = stack.pop()
                width = index - last_index - 1
                if width > 0 :
                    capacity +=  (height[last_index] - greatest_till_now) * width
                greatest_till_now = max(greatest_till_now, height[last_index])
            if stack:
                curr_width = (index - stack[-1] -1)
                if curr_width > 0:
                    capacity += (min(height[stack[-1]], h) - greatest_till_now) * curr_width
            stack.append(index)
        return capacity

        