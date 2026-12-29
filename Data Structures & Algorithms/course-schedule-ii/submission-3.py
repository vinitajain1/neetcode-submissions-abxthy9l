class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        result = []
        visited = set()
        cycle = set()
        prereq = {i:[] for i in range(numCourses)}
        for a,b in prerequisites:
            prereq[a].append(b)
        
        def dfs(crs):
            if crs in cycle:
                return False
            if crs in visited:
                return True
            cycle.add(crs)
            for i in prereq[crs]:
                    if not dfs(i):
                        return False
            cycle.remove(crs)
            visited.add(crs)
            result.append(crs)
            return True

        for i in range(numCourses):
                if not dfs(i):
                    return []
        return result