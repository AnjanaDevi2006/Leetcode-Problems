class Solution {
    public int[] arrayChange(int[] nums, int[][] operations) {
        
        int[] map = new int[1000005];
        for (int i = 0; i < nums.length; i++) {
            map[nums[i]] = i+1;
        }

        for (int i = 0; i < operations.length; i++) {
            int idx = map[operations[i][0]];
            nums[idx-1] = operations[i][1];
            map[nums[idx-1]] = idx;
        }

        return nums;
    }
}