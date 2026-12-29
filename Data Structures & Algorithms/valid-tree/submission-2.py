class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges)>=n or n<=0:
            return False
        adj = {i:[] for i in range(n)}
        for a,b in edges:
            adj[a].append(b)
            adj[b].append(a)
        visited = set()
        def dfs(i,prev):
            if i in visited:
                return False
            visited.add(i)
            for e in adj[i]:
                if e==prev:
                    continue
                if not dfs(e,i):
                    return False
            return True

        return dfs(0,-1) and len(visited)==n