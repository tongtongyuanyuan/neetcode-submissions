class Solution:
    def trap(self, height: List[int]) -> int:
        left = 0
        right = len(height) - 1
        left_max = right_max = 0
        res = 0 

        while left <= right:
            if left_max <= right_max:
                # 右边已经有一根至少和 left_max 一样高的挡板，
                # 所以可以先结算 left 这一格
                left_max = max(left_max, height[left])

                # 先更新再相减。如果当前柱子成了新高，这格加 0
                res += left_max - height[left]
                left += 1
            
            else:
              right_max = max(right_max, height[right])
              res += right_max - height[right]
              right -= 1
        
        return res
 