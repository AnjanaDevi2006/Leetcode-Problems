class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        if not intervals:
            return 0

        # 끝점(end) 기준 오름차순 정렬
        intervals.sort(key=lambda x: x[1])

        removals = 0
        last_end = intervals[0][1]

        for start, end in intervals[1:]:
            if start < last_end:
                # 겹치므로 현재 구간을 제거 (더 일찍 끝나는 last_end를 유지)
                removals += 1
            else:
                # 겹치지 않으므로 기준 끝점을 갱신
                last_end = end

        return removals