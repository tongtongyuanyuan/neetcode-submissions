class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        dict = set(wordDict)
        queue = deque([0])
        visited = {0}

        while queue: 
            start = queue.popleft()

            for end in range(start + 1, len(s) + 1): 
                if end in visited: 
                    continue 
                
                if s[start: end] in dict: 
                    if end == len(s): 
                        return True 
                    
                    queue.append(end)
                    visited.add(end)

        return False