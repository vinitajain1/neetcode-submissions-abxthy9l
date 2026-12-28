class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows = len(heights)
        cols = len(heights[0])
        pacific = set()
        atlantic = set()
        result = []
        directions = [[0,1],[1,0],[0,-1],[-1,0]]
        def dfs(r,c,visited,prevHeight):
            if r<0 or c<0 or r>=rows or c>=cols or (r,c) in visited or heights[r][c]<prevHeight:
                return 
            visited.add((r,c))
            for dr,dc in directions:
                row,col = r+dr,c+dc
                dfs(row,col,visited,heights[r][c])
        for col in range(cols):
            dfs(0,col,pacific,heights[0][col])
        for row in range(rows):
            dfs(row,0,pacific,heights[row][0])
        for col in range(cols):
            dfs(rows-1,col,atlantic,heights[rows-1][col])
        for row in range(rows):
            dfs(row,cols-1,atlantic,heights[row][cols-1])  

        for i in range(rows):
            for j in range(cols):
                if (i,j) in pacific and (i,j) in atlantic:
                    result.append([i,j])
        return result      