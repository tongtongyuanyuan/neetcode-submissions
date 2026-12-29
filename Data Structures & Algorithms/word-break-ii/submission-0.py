class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> List[str]:
        words = set(wordDict)
        memo = {}

        def dfs(start): 
            if start == len(s): 
                return [""] # 切完了，留一个空后缀让上层拼出最后一个词

            if start in memo: 
                return memo[start]

            res = []

            for end in range(start + 1, len(s) + 1): 
                word = s[start: end]
                if word not in words: 
                    continue 

                for suffix in dfs(end): 
                    if suffix: 
                        res.append(word + " " + suffix) # 当前单词 + 空格 + 剩余句子
                    else: 
                        res.append(word) # 最后一个词，末尾不加空格

            
            memo[start] = res 
            return res
        
        return dfs(0)

