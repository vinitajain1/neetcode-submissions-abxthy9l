class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        minHeap = [[0,0,0]]
        visit = set()
        rows = len(heights)
        cols = len(heights[0])
        directions = [[1,0],[0,1],[-1,0],[0,-1]]
        while minHeap:
            diff,r,c = heapq.heappop(minHeap)
            if (r,c)==(rows-1,cols-1):
                return diff
            if (r,c) in visit:
                continue
            visit.add((r,c))
            for dr,dc in directions:
                row,col = dr+r,dc+c
                if row<0 or col<0 or row>=rows or col>=cols or (row,col) in visit:
                    continue
                newDiff = max(diff,abs(heights[r][c]-heights[row][col]))
                heapq.heappush(minHeap,[newDiff,row,col])
        return 0