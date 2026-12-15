class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {} 
        left = 0 
        res = 0 

        for right, char in enumerate(s): 
            count[char] = count.get(char, 0) + 1

            while right - left + 1 - max(count.values()) > k: 
                char_out = s[left]
                count[char_out] -= 1
                
                left += 1

            res = max(right - left + 1, res)
        
        return res
