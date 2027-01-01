class Solution:
    def predictPartyVictory(self, senate: str) -> str:
         senate = list(senate)
         R,D = deque(),deque()
         for i,ch in enumerate(senate):
            if ch =="R":
                R.append(i)
            else:
                D.append(i)
         while D and R:
            r,d = R.popleft(),D.popleft()
            if r<d:
                R.append(r+len(senate))
            else:
                D.append(d+len(senate))
         return "Radiant" if R else "Dire"
