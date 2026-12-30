class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        if not intervals:
            return 0

        
        intervals.sort(key=lambda x: x[1])

        removals = 0
        last_end = intervals[0][1]

        for start, end in intervals[1:]:
            if start < last_end:
                removals += 1
            else:
                last_end = end

        return removals