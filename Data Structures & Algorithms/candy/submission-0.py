class Solution:
    def candy(self, ratings: List[int]) -> int:
        arr = [1]*len(ratings)
        n=len(ratings)

        for i in range(1,n):
            if ratings[i-1]<ratings[i]:
                arr[i]=1+arr[i-1]
        
        for i in range(n-2,-1,-1):
            if ratings[i+1]<ratings[i]:
                arr[i]=max(arr[i],arr[i+1]+1)
        return sum(arr)
