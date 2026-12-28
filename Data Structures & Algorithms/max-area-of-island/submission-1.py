class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        visited = set()
        rows = len(grid)
        cols = len(grid[0])
        maxArea = 0
        directions = [[0,1],[1,0],[-1,0],[0,-1]]
        def dfs(i,j):
            if i<0 or j<0 or i>=rows or j>=cols or (i,j) in visited or grid[i][j]==0:
                return 0
            visited.add((i,j))
            area = 1
            for dr,dc in directions:
                row,col = i+dr,j+dc
                area+=dfs(row,col)
            return area

        for i in range(rows):
            for j in range(cols):
                if grid[i][j]==1 and (i,j) not in visited:
                    area = dfs(i,j)
                    maxArea = max(maxArea,area)
        return maxArea