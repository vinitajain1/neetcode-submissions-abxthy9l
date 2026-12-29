class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        minHeap = [(0,tuple(points[0]))]
        mst=0
        visited = set()
        def distance(p1,p2):
            x1,y1 = p1
            x2,y2 = p2
            return (abs(x1-x2)+abs(y1-y2))
        while minHeap:
            dist,point = heapq.heappop(minHeap)
            if point in visited:
                continue
            mst+=dist
            visited.add(point)
            for point2 in points:
                if tuple(point2) in visited:
                    continue
                heapq.heappush(minHeap,(distance(point,point2),tuple(point2)))
        return mst