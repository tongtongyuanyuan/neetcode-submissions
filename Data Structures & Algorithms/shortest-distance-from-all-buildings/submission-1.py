class Solution:
    def shortestDistance(self, grid: List[List[int]]) -> int:
        
        if not grid or not grid[0]: 
            return -1


        m, n = len(grid), len(grid[0])

        distance = [[0] * n for _ in range(m)]
        reach = [[0] * n for _ in range(m)]

        buildingCount = 0 

        
        # 第一遍：数建筑，每栋建筑单独做一次 BFS
        for i in range(m): 
            for j in range(n): 

                if grid[i][j] == 1: 
                    buildingCount += 1
                    self.bfs(grid, i, j, distance, reach)



        # 第二遍：所有 BFS 都结束了，建筑总数已经确定
        res = float("inf")
        for i in range(m): 
            for j in range(n): 
                if grid[i][j] == 0 and reach[i][j] == buildingCount: 
                    res = min(res, distance[i][j])

        if res == float("inf"): 
            return -1

        return res



    def bfs(self, grid, i, j, distance, reach): 
        
        m, n = len(grid), len(grid[0])

        queue = deque([(i, j)])
        visited = set([(i, j)])

        directions = [(0, 1), (0, -1), (-1, 0), (1, 0)]

        steps = 0 

        while queue: 
            size = len(queue)
            steps += 1

            for _ in range(size): 
                
                x, y = queue.popleft()

                for dr, dc in directions: 
                    nextX = x + dr
                    nextY = y + dc

                    if nextX < 0 or nextX >= m: 
                        continue 
                
                    if nextY < 0 or nextY >= n: 
                        continue 

                    if grid[nextX][nextY] != 0:  #只能找空地
                        continue 

                    if(nextX, nextY) in visited: 
                        continue 

                    visited.add((nextX, nextY))
                    queue.append((nextX, nextY))

                    distance[nextX][nextY] += steps
                    #累加能够到达该空地的建筑数量
                    reach[nextX][nextY] += 1

                    
                    

