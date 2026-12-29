class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        adj = defaultdict(list)
        for (e1,e2),val in zip(equations,values):
            adj[e1].append([e2,val])
            adj[e2].append([e1,1/val])
        res = []
        def bfs(src,target):
            if src not in adj or target not in adj:
                return -1
            visited = set()
            queue = deque()
            queue.append([src,1])
            visited.add(src)
            while queue:
                node,wt = queue.popleft()
                if node ==target:
                    return wt
                for n,w in adj[node]:
                    if n not in visited:
                        queue.append([n,w*wt])
                        visited.add(n)
            return -1
        for src,target in queries:
            res.append(bfs(src,target))
        return res