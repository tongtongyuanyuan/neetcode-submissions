class Solution {
    public int subarraySum(int[] nums, int k) {
        if(nums == null || nums.length == 0) {
            return 0;
        }

        int res = 0; 
        int n = nums.length;
        Map<Integer, Integer> count = new HashMap<>(); //记录 之前出现过的前缀和 和其出现次数
        count.put(0, 1);//preSum
        int[] preSum = new int[n + 1];
        preSum[0] = 0;

        for(int i = 1; i <= n; i++) {
            preSum[i] = preSum[i-1] + nums[i-1];

            //当前前缀和 - 之前某个前缀和 = 中间这段子数组的和

            //当前前缀和 - 之前某个前缀和 = K 所以：之前某个前缀和 = 当前前缀和 - k. 

           if(count.containsKey(preSum[i] - k)) {
              res += count.get(preSum[i] - k); 
           }

           if(!count.containsKey(preSum[i])) {
               count.put(preSum[i], 1);
           } else{
               count.put(preSum[i], count.get(preSum[i]) + 1);
           }
        }
        return res;
    }
}