# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# class Solution:
#     def maxDepth(self, root: Optional[TreeNode]) -> int:
#         self.ans = 0 
#         self.dfs(root, 1)
#         return self.ans 

#     def dfs(self, node, depth): 
#         if not node: 
#             return 
        
#         self.ans = max(self.ans, depth)

#         self.dfs(node.left, depth + 1)
#         self.dfs(node.right, depth + 1)

#bfs traversal 
from collections import deque

class Solution: 
    def maxDepth(self, root: Optional[TreeNode]) -> int: 
        if not root: 
            return 0 

        queue = deque([root])
        depth = 0 

        while queue: 
            for _ in range(len(queue)):
                node = queue.popleft() 

                if node.left: 
                    queue.append(node.left)

                if node.right: 
                    queue.append(node.right)
            
            depth += 1

        return depth