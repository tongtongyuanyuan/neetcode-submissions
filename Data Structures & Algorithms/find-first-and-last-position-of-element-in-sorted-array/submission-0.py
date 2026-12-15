class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        n = len(nums)
        lb = self.lower_bounder(nums, target)

        if lb == n or nums[lb] != target: 
            return [-1, -1]

        ub = self.upper_bound(nums, target)

        return [lb, ub - 1]

    
    #first index with nums[i] >= target
    def lower_bounder(self, nums: List[int], target: int) -> int: 
        left, right = 0, len(nums)
        while left < right: 
            mid = (left + right) // 2
            if(nums[mid] < target): 
                left = mid + 1
            else: 
                right = mid 
        
        return left
    
    #first index with nums[i] > target
    def upper_bound(self, nums: List[int], target: int) -> int: 
        left, right = 0, len(nums)
        while left < right: 
            mid = (left + right) // 2
            if(nums[mid] <= target): 
                left = mid + 1
            else: 
                right = mid
        return right   