class Solution:
    def minWindow(self, s: str, t: str) -> str:
        count = Counter(t)
        have = 0
        need = len(count)
        l,r=0,0
        window = defaultdict(int)
        res = [-1,-1]
        resLen = float('inf')
        while r<len(s):
            ch = s[r]
            window[ch]+=1
            if ch in count and count[ch]==window[ch]:
                have+=1
            while have==need:
                if r-l+1<resLen:
                    res = [l,r]
                    resLen = r-l+1
                window[s[l]]-=1
                if s[l] in count and window[s[l]] < count[s[l]]:
                    have-=1
                l+=1
            r+=1
        l,r = res
        return s[l:r+1] if resLen!=float('inf') else ""
