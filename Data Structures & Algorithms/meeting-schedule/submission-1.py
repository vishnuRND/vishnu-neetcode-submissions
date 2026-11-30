"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        stack = list()
        intervals.sort(key= lambda x:x.start)
        for interval in intervals:
                if stack and interval.start < stack[-1].end:
                    return False
                stack.append(interval)
        return True