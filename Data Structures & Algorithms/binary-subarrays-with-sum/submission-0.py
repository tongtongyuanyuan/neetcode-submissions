class Solution:
    def numSubarraysWithSum(self, nums: List[int], goal: int) -> int:
        count={0:1}
        prefix_sum = 0
        res = 0
        

        for num in nums: 

            prefix_sum += num 

            need = prefix_sum - goal

            res += count.get(need, 0)

            count[prefix_sum] = count.get(prefix_sum, 0) + 1
        
        return res