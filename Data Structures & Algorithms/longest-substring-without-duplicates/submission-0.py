class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        char_idx_map = {} 
        left = 0 
        res = 0

        for right in range(len(s)):

            c = s[right]

            if c in char_idx_map: 

                left = max(left, char_idx_map[c] + 1)
            
            char_idx_map[c] = right

            res = max(res, right - left + 1)
        
        return res
        