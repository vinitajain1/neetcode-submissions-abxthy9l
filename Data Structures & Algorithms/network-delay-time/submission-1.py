class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        minHeap = [[0,k]]
        visit = set()
        minTime = 0
        adj = defaultdict(list)
        for u,v,t in times:
            adj[u].append([v,t])
        while minHeap:
            time,node = heapq.heappop(minHeap)
            if node in visit:
                continue
            visit.add(node)
            minTime = max(minTime,time)
            for nei,t in adj[node]:
                if nei not in visit:
                    heapq.heappush(minHeap,[t+time,nei])
        return minTime if len(visit)==n else -1
