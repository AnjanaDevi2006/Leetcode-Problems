def binary_search(nums, target, invalid):
    upper = len(nums) - 1
    lower = 0
    while (upper >= lower) and upper >= 0 and lower <= len(nums) - 1:
        midpoint = ((upper - lower) // 2) + lower
        if nums[midpoint] == target:
            if midpoint == invalid:
                print("???", midpoint, invalid, nums[midpoint], target)
                if nums[midpoint + 1] == target:
                    return midpoint + 1
                elif nums[midpoint - 1] == target:
                    return midpoint - 1
                return -1
            return midpoint
        elif nums[midpoint] > target:
            upper = midpoint - 1
        else:
            lower = midpoint + 1
    return -1

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:

        nums2 = [*nums]
        nums2.sort()
        values = []
        for i, num in enumerate(nums2):
            target_2 = target - num
            ind_of_target_2 = binary_search(nums2, target_2, i)
            print(target_2, ind_of_target_2, nums2[ind_of_target_2])
            if ind_of_target_2 != -1:
                values = [num, nums2[ind_of_target_2]]
                break
        print("????", values)
        assert len(values) == 2
        print(values)
        solution = []
        for i, num in enumerate(nums):
            if num in values:
                solution.append(i)
        return solution 