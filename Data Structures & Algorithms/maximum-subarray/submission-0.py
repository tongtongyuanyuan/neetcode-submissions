class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        current_sum = nums[0]
        res = nums[0]

        for i in range(1, len(nums)):
            num = nums[i]
 

            # 以当前数字结尾的最大子数组和
            current_sum = max(num, current_sum + num)
            
            # 所有位置中，最大的子数组和
            res = max(res, current_sum)
        
        return res
    