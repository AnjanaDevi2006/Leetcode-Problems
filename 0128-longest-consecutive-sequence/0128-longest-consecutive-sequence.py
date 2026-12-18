class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
       s=set(nums)
       maximum=0

       for i in s:
        if i-1 not in s:
            count=1
            while i+count in s:
                count += 1
            maximum = max(maximum,count)
       return maximum