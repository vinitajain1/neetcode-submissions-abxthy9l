class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        courses_taken = []
        prereq = {i:[] for i in range(numCourses)}
        for a,b in prerequisites:
            prereq[a].append(b)
        visited = set()

        def dfs(crs):
            if crs in visited:
                return False
            visited.add(crs)
            for i in prereq[crs]:
                if not dfs(i):
                    return False
            visited.remove(crs)
            prereq[crs] = []
            return True


        for crs in range(numCourses):
            if not dfs(crs):
                return False
        return True