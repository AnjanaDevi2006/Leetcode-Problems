class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        result = []

        for i in range(len(intervals)):
            # New intervals ends before the current one started, add the new interval and just append the rest
            if newInterval[1] < intervals[i][0]:
                result.append(newInterval)
                return result + intervals[i:]
            # The new interval starts before the current one ended, so just the current interval
            elif newInterval[0] > intervals[i][1]:
                result.append(intervals[i])
            # Overlapping happens
            else:
                newInterval = [min(newInterval[0], intervals[i][0]), max(newInterval[1], intervals[i][1])]
            
        result.append(newInterval)
        return result