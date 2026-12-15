class Solution:
    def subarraysDivByK(self, nums: List[int], k: int) -> int:
        count = {0:1}
        prefix_sum = 0
        res = 0 

        for num in nums: 
            prefix_sum += num

            remainder = prefix_sum % k
            
            # 之前有几个相同余数，就新增几个合法子数组
            res += count.get(remainder, 0)

             # 查询完，再记录当前余数
            count[remainder] = count.get(remainder, 0) + 1

        return res