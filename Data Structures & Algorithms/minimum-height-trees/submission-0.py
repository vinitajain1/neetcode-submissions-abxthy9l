class Solution:
    def findMinHeightTrees(self, n: int, edges: List[List[int]]) -> List[int]:
        if n==1:
            return [0]
        adj = defaultdict(list)
        indegree = defaultdict(int)
        for e1,e2 in edges:
            adj[e1].append(e2)
            adj[e2].append(e1)
            indegree[e1]+=1
            indegree[e2]+=1
        leaves = deque()
        for e,l in adj.items():
            if len(l)==1:
                leaves.append(e)
        while leaves:
            if n<=2:
                return list(leaves)
            for _ in range(len(leaves)):
                node = leaves.popleft()
                n-=1
                for nei in adj[node]:
                    indegree[nei]-=1
                    if indegree[nei]==1:
                        leaves.append(nei)

