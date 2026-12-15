class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        
        n=len(nums)-1
        n1=set(nums)
        if len(nums)==len(n1):
            return False
        else:
            return True
                    