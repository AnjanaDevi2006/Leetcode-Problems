class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda pair: pair[1])

        remove = 0
        prev_end = float('-inf')

        for strt, end in intervals:
            if strt < prev_end:
                remove += 1
                continue
            prev_end = end
        
        return remove