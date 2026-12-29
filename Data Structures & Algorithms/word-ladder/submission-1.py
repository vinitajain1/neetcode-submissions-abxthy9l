class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        adj = defaultdict(list)
        for word in wordList:
            for i in range(len(word)):
                pattern = word[:i]+"*"+word[i+1:]
                adj[pattern].append(word)
        
        queue = deque()
        visited = set()
        queue.append(beginWord)
        visited.add(beginWord)
        res = 0
        while queue:
            res+=1
            for _ in range(len(queue)):
                word = queue.popleft()
                if word==endWord:
                    return res
                for i in range(len(word)):
                    pattern = word[:i]+"*"+word[i+1:]
                    for nei in adj[pattern]:
                        if nei not in visited:
                            visited.add(nei)
                            queue.append(nei)
        return 0