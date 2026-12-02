class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l,r=0,len(heights)-1
        output=0
        while l<r:
            output=max(output, (r-l)*min(heights[r],heights[l]))
            if heights[l]>heights[r]: r-=1
            elif heights[l]<heights[r]: l+=1
            else: l+=1
        return output