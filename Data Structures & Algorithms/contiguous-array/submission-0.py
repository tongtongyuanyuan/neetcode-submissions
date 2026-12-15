class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        prefix_sum = 0
        first_idx = {0:-1}
        res = 0

        for i, num in enumerate(nums): 
            prefix_sum += -1 if num == 0 else 1

            if prefix_sum in first_idx:

                res = max(res, i - first_idx[prefix_sum])

            else: 
                first_idx[prefix_sum] = i
        
        return res

