class Solution {
    public int shipWithinDays(int[] weights, int days) {
       int low=0;
       int high=0;
       for(int w:weights){
        low=Math.max(low,w);
        high+=w;
       }
       int ans=0;
       while(low<=high){
        int cap=low+(high-low)/2;
        if(canship(weights,days,cap)){
            ans=cap;
            high=cap-1;
        }
        else{
            low=cap+1;
        }
       }
       return ans;
    }
    private boolean canship(int[] weights,int days,int cap){
        int d=1,curr=0;
        for(int w:weights){
            if(curr+w>cap){
                d++;
                curr=w;
            }
            else{
                curr+=w;
            }
        }
        return d<=days;
    }
}