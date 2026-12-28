class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        m, n = len(board), len(board[0])
        directions = [(-1, 0), (1,0), (0, 1), (0, -1)]

        def dfs(row, col, idx): 
            if board[row][col] != word[idx]: 
                return False 
            
            if idx == len(word) - 1: 
                return True 

            save = board[row][col]
            board[row][col] = "#"

            found = False

            for dr,dc in directions: 
                next_row = row + dr
                next_col = col + dc

                if 0 <= next_row < m and 0 <= next_col < n: 
                    if dfs(next_row, next_col, idx + 1): 
                        found = True 
                        break 

            board[row][col] = save # 回溯时恢复原来的字符
            return found 

        
        for row in range(m): 
            for col in range(n): 
                if dfs(row, col, 0): 
                    return True 
        
        return False
                 
