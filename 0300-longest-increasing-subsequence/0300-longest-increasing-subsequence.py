import bisect
from typing import List


class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        # tails[k] holds the smallest possible tail value of an increasing
        # subsequence of length (k + 1) found so far.
        tails: List[int] = []

        for num in nums:
            # Because the sequence must be strictly increasing, find the first
            # element >= num using lower bound (bisect_left).
            idx = bisect.bisect_left(tails, num)
# beats 100%
            if idx == len(tails):
                tails.append(num)
            else:
                tails[idx] = num

        return len(tails)