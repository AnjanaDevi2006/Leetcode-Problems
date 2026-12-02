class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        low,high=max(weights),sum(weights)
        ans=high
        while low<=high:
            mid=(low+high)//2
            if self.canship(weights,days,mid):
                ans=mid
                high=mid-1
            else:
                low=mid+1
        return ans
    def canship(self,weights,days,cap):
        d=1
        curr=0
        for w in weights:
            if curr+w>cap:
                d+=1
                curr=w
            else:
                curr+=w
        return d<=days