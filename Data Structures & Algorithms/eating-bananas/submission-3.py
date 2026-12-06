class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        m=max(piles)
        answer=m
        l,r=1,m-1
        while l<=r:
            mid=(l+r)//2
            s=0
            for p in piles:
                s+=math.ceil(p/mid)
            if s<=h:
                answer=min(answer, mid)
                r=mid-1
            else: l=mid+1
        return answer
        