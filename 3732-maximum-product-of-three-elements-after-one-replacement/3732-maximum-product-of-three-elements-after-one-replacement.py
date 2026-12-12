class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max1 = max2 = float('-inf')
        min1 = min2 = float('inf')
        for n in nums:
            if n > max1:
                max1, max2 = n, max1
            elif n > max2:
                max2 = n
            if n < min1:
                min1, min2 = n, min1
            elif n < min2:
                min2 = n
        comparison = (abs(min1 * min2), abs(min1 * max1), abs(max1 * max2))
        return max(comparison) * pow(10, 5)

# PBOI:
# Pen and Paper: Given an integer array nums, you must replace exactly one element in the array with any integer value in the provided range (its huge).
# After performing this single replacement, determine the maximum possible product of any three elements at distinct indices from the modified array.
# Return an integer denoting the maximum product possible.
# Wait, this is the same as the previous problem, the maximum product of three indices, but with a twist. The twist can be reworked into a simplier approach.
# We just find the maximum and minimum product of any three indices, and then mutiply by the max pos or neg value in the range to get the answer, depending on the sign of the product of the three indices.
#
# Brute Force: Triple nested for loop. Then do the constant multiplcation at the end
#
# Optimize: Use DP. The idea is that we iterate once and while doing so, keep track of the three largest and three smallest values, updating on each iteration. Or you sort and take the first and last three.
# You then get 4 products: 3 smallest, 2 smallest and largest, smallest and 2 largest, 3 largest. Then you multiply in the largest value from the range and adjust the sign accordingly.
# Oh, wait! This doesn't work as we need to replace an element in the array with the value! This means that we need to replace the smallest element in our results with the max, in such a way that it yields the largest product.
# In other words, track just the 2 smallest and 2 largest, the third, replaced value is the large one! That just pads 0's lol
# Time Complexity: O(n) or O(n log n), single iteration versus sort
# Space Complexity: O(1)
#
# Implement