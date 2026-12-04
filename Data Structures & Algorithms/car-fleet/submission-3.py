class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
       cars = list(zip(position, speed))
       cars.sort(reverse = True)
       stack = list()
       for pos, speed in cars:
            jumps = ((target-pos)/speed)
            stack.append(jumps)
            if len(stack) >= 2 and stack[-1] <= stack[-2]:
                stack.pop()
       return len(stack)
     
            