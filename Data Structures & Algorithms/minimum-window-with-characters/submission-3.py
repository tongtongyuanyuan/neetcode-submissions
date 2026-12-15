class Solution:
    def minWindow(self, s: str, t: str) -> str:
        need = Counter(t)
        missing = len(t)
        min_len = len(s) + 1

        left = 0 
        begin = 0

        for right, char in enumerate(s):
            if char in need: 
                need[char] -= 1

                if need[char] >= 0: 
                    missing -= 1. #missing = len(t) , tips:including duplicate, missing count the duplicate character's number as well
                

                while missing == 0: 
                    window_len = right - left + 1
                    if window_len < min_len:
                       min_len = window_len
                       begin = left #min_len 和 begin 没有一起更新。


                    char_out = s[left]
                    if char_out in need: 
                        need[char_out] += 1 #马上要移出left这个字符，恢复一次需求
                        if need[char_out] > 0:  #需求>0了说明target里面需要这个字母了
                            missing += 1
                    
                    left += 1 #都找到之后移动left
        
        if min_len > len(s):
            return ""
        
        return s[begin: begin + min_len]