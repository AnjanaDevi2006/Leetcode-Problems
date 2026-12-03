import math
from typing import List


class Solution:
    def minSpeedOnTime(self, dist: List[int], hour: float) -> int:
        low, high = 1, 10**7
        ans = -1
        while low <= high:
            mid = low + (high - low) // 2
            if self.canReach(dist, hour, mid):
                ans = mid
                high = mid - 1
            else:
                low = mid + 1
        return ans

    def canReach(self, dist: List[int], hour: float, speed: int) -> bool:
        time = 0.0
        for i in range(len(dist)):
            t = dist[i] / speed
            if i != len(dist) - 1:
                time += math.ceil(t)
            else:
                time += t
        return time <= hour
