class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        rows = len(grid)
        cols = len(grid[0])
        visited = set()
        queue = deque()
        directions = [[0,1],[1,0],[0,-1],[-1,0]]
        for i in range(rows):
            for j in range(cols):
                if grid[i][j]==0:
                    queue.append([i,j])
                    visited.add((i,j))
        dist = 0
        while queue:
            for i in range(len(queue)):
                row,col = queue.popleft()
                grid[row][col]=dist
                for dr,dc in directions:
                    r = dr+row
                    c = dc+col
                    if r<0 or c<0 or r>=rows or c>=cols or grid[r][c]==-1 or (r,c) in visited:
                        continue
                    queue.append([r,c])
                    visited.add((r,c))
            dist+=1
        
