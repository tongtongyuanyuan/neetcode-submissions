class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort() 
        return self.nSumTarget(nums, 4, 0, target)
    

    def nSumTarget(self, nums: List[int], n:int, start: int, target: int) -> List[List[int]]:
        sz = len(nums)
        res = []

        #base guard
        if n < 2 or sz - start < n: 
            return res

        if n == 2: 
            lo, hi = start, sz - 1
            while lo < hi: 
                left = nums[lo]
                right = nums[hi]
                curr_sum = left + right 

                if curr_sum < target: 
                    while lo < hi and nums[lo] == left: 
                        lo += 1
                elif curr_sum > target: 
                    while lo < hi and nums[hi] == right:
                        hi -= 1 
                else: 
                    res.append([left, right])
                    while lo < hi and nums[lo] == left: 
                        lo += 1 
                    while lo < hi and nums[hi] == right: 
                        hi -= 1
            return res

        #recursive
        for i in range(start, sz - n + 1): 
            if i > start and nums[i] == nums[i - 1]: 
                continue 
            # ---------- pruning ----------
            # smallest sum starting at nums[i]: nums[i] + the next (n-1) smallest
            if nums[i] + sum(nums[i+1:i+n]) > target: 
                break 
            # largest sum starting at nums[i]: nums[i] + the (n-1) largest
            if nums[i] + sum(nums[sz - n + 1: sz]) < target: 
                continue 
            
            sub = self.nSumTarget(nums, n - 1, i + 1, target - nums[i])
            for arr in sub: 
                res.append([nums[i]] + arr)
        
        return res
            

