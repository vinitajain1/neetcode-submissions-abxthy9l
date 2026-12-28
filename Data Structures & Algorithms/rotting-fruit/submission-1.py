class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        minutes = 0
        queue = deque()
        visit = set()
        rows = len(grid)
        cols = len(grid[0])
        directions = [[0,1],[1,0],[0,-1],[-1,0]]
        for i in range(rows):
            for j in range(cols):
                if grid[i][j]==2:
                    queue.append((i,j))
                    visit.add((i,j))
        while queue:
            found=False
            for _ in range(len(queue)):
                i,j = queue.popleft()
                for dr,dc in directions:
                    row = i+dr
                    col = j+dc
                    if row<0 or col<0 or row>=rows or col>=cols or grid[row][col]==0 or grid[row][col]==2:
                        continue
                    if grid[row][col]==1:
                        found=True
                        grid[row][col]=2
                        queue.append((row,col))
            if found:
                minutes+=1
        for i in range(rows):
            for j in range(cols):
                if grid[i][j]==1:
                    return -1
        return minutes
                