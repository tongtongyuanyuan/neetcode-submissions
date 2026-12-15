class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        
        def can_finish(capacity: int) -> bool: 

            days_needed = 1
            current_weight = 0 

            for w in weights: 

                if current_weight + w > capacity: 
                    days_needed += 1
                    current_weight = 0 

                current_weight += w
            
                if days_needed > days: 
                    return False 

            return True 

        left, right = max(weights), sum(weights)

        while left < right: 

            mid = (left + right) // 2

            if can_finish(mid): 
                right = mid 
            else: 
                left = mid + 1

        return left 