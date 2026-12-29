class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        answer = []
        adj = {i:[] for i in range(numCourses)}
        indegree = [0]*numCourses
        for e1,e2 in prerequisites:
            adj[e1].append(e2)
            indegree[e2]+=1
        queue = deque()
        for e in range(numCourses):
            if indegree[e]==0:
                queue.append(e)
        prereq = defaultdict(set)
        while queue:
            edge = queue.popleft()
            for crs in adj[edge]:
                prereq[crs].add(edge)
                for p in prereq[edge]:
                    prereq[crs].add(p)
                indegree[crs]-=1
                if indegree[crs]==0:
                    queue.append(crs)

        for u,v in queries:
            answer.append(u in prereq[v])
        return answer