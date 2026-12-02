class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key = lambda x: x[1])
        stack = list()
        count = 0
        for i in range(len(intervals)):
                if stack and intervals[i][0] < stack[-1][1]:
                    count+=1
                    continue
                stack.append(intervals[i])
        return count
        