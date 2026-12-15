class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        left = 0 
        window_sum = 0 
        res = len(nums) + 1

        for right, num in enumerate(nums): 
            window_sum += num 

            while window_sum >= target: 
                res = min(res, right - left + 1) 
                window_sum -= nums[left]
                left += 1

        return res if res <= len(nums) else 0