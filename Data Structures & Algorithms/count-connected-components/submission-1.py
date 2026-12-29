class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        count = 0
        adj = {i:[] for i in range(n)}
        for e1,e2 in edges:
            adj[e1].append(e2)
            adj[e2].append(e1)
        visited = set()

        def dfs(i):
            if i in visited:
                return
            visited.add(i)
            for j in adj[i]:
                dfs(j)
            return 

        for i in range(n):
            if i not in visited:
                count+=1
                dfs(i)
        return count