class Solution:
    def trap(self, height: List[int]) -> int:
        stack = list()
        capacity = 0
        for index, h in enumerate(height):
            while stack and height[stack[-1]] <= h:
                mid = height[stack.pop()]
                if stack:
                    right = h
                    left = height[stack[-1]]
                    hei = min(left, right) - mid
                    w = (index - stack[-1]) - 1
                    capacity += (hei * w)
            stack.append(index)
        return capacity

        