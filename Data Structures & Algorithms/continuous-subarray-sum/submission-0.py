class Solution:
    def checkSubarraySum(self, nums: List[int], k: int) -> bool:
        first_index = {0: -1}
        prefix = 0

        for i, num in enumerate(nums):
            prefix += num
            remainder = prefix % k

            if remainder in first_index:
                if i - first_index[remainder] >= 2:
                    return True
            else:
                # 同一个余数，只保留最早出现的位置
                first_index[remainder] = i

        return False