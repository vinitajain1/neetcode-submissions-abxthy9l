class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        if "0000" in deadends:
            return -1
        queue = deque()
        visited = set(deadends)
        queue.append(["0000",0])
        visited.add("0000")
        def children(lock):
            child = []
            for i in range(4):
                digit = str((int(lock[i])-1)%10)
                c1 = lock[:i]+digit+lock[i+1:]
                digit = str((int(lock[i])+1)%10)
                c2 = lock[:i]+digit+lock[i+1:]
                child.append(c1)
                child.append(c2)    
            return child       
        while queue:
            lock,turn = queue.popleft()
            if lock==target:
                return turn
            for child in children(lock):
                if child not in visited:
                    queue.append([child,turn+1])
                    visited.add(child)
        return -1