# class Solution:
#    def twoSum(self, nums:List[int],target: int) -> List[int]:
#     left = 0
#     right = len(nums) - 1

#     while left < right: 
#         total = nums[left] + nums[right]

#         if total == target: 
#             return [left, right]
#         elif total < target: 
#             left += 1
#         else: 
#             right -= 1
        
class Solution: 
    def twoSum(self, nums: list[int], target: int) -> List[int]: 
        hashmap = {}

        for i, num in enumerate(nums): 

            complement = target - num 

            if complement in hashmap: 
                return [hashmap[complement], i]

            hashmap[num]= i