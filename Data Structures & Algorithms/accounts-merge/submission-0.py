class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        mergedAcc = []
        currAcc = []
        visited = set()
        adj = defaultdict(list)
        for acc in accounts:
            firstEmail = acc[1]
            for email in acc[2:]:
                adj[firstEmail].append(email)
                adj[email].append(firstEmail)
        
        def dfs(email):
            visited.add(email)
            currAcc.append(email)
            for e in adj[email]:
                if e not in visited:
                    dfs(e)

        for acc in accounts:
            name = acc[0]
            if acc[1] not in visited:
                currAcc = []
                dfs(acc[1])
                mergedAcc.append([acc[0]] + sorted(currAcc))
        return mergedAcc
        