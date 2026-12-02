"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        intervals.sort(key=lambda x: x.start)
        stack = list()
        result = 0
        for interval in intervals:
            while stack and interval.start >= stack[0]:
                    heapq.heappop(stack)
            heapq.heappush(stack, interval.end)
            result = max(result, len(stack))
        return result
        