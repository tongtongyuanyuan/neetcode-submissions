class Solution:
    def maxSubarraySumCircular(self, nums: list[int]) -> int:
        curr_min = nums[0]
        curr_max = nums[0]
        total = nums[0]
        max_sum = nums[0]
        min_sum = nums[0]


        #构建prefixsum 的同时比较maxsum, minsum, 然后计算得到最大的subarray 
        for i in range(1, len(nums)): 
            num = nums[i]

            # 以当前位置结尾的最大子数组和
            #curr_max = max(curr_max, curr_max + num) --> 不对
            curr_max = max(num, curr_max + num) #如果num 是负数
            max_sum = max(curr_max, max_sum)

           # 以当前位置结尾的最小子数组和
            curr_min = min(num, curr_min + num)
            min_sum = min(min_sum, curr_min)

            total += num 

           # 全部是负数时，直接返回最大的那个数, 全是负数的时候, total - 整个数组(min_sum就是最小的, 当都是负数的时候)

        #below is outside the loop since above loop can calculate a max_sum  
        if max_sum < 0: 
           return max_sum 
        
        return max(max_sum, total - min_sum)
           
            