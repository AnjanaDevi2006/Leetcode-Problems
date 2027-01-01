class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        expected_sum = 0
        n = len(nums)

        target_sum = n * (n+1) // 2
        for i in nums:
            expected_sum += i
        
        return target_sum - expected_sum