class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visited = set()
        rows = len(grid)
        cols = len(grid[0])
        islands = 0
        directions = [[0,1],[1,0],[-1,0],[0,-1]]
        def dfs(i,j):
            if i<0 or j<0 or i>=rows or j>=cols or (i,j) in visited or grid[i][j]=="0":
                return 
            visited.add((i,j))
            for dr,dc in directions:
                row,col = i+dr,j+dc
                dfs(row,col)

        for i in range(rows):
            for j in range(cols):
                if grid[i][j]=="1" and (i,j) not in visited:
                    islands+=1
                    dfs(i,j)
        return islands