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
        for interval in intervals:
            if stack and interval.start >= stack[0]:
                    heapq.heappop(stack)
            heapq.heappush(stack, interval.end)
        return len(stack)
        