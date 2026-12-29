class Solution:
    def solve(self, board: List[List[str]]) -> None:
        rows = len(board)
        cols = len(board[0])
        directions = [[0,1],[1,0],[0,-1],[-1,0]]
        def dfs(i,j):
            if i<0 or j<0 or i>=rows or j>=cols or board[i][j]!="O":
                return
            board[i][j]="T"
            for dr,dc in directions:
                dfs(dr+i,dc+j)

        for i in range(rows):
            for j in range(cols):
                if i==0 or j==0 or i==rows-1 or j==cols-1:
                    dfs(i,j)
        
        for i in range(rows):
            for j in range(cols):
                if board[i][j]=="O":
                    board[i][j]="X"
        
        for i in range(rows):
            for j in range(cols):
                if board[i][j]=="T":
                    board[i][j]="O"