class Solution:
    def search(self, nums: List[int], target: int) -> int:
        if len(nums)==1:
            if target==nums[0]: return 0
            else: return -1
        if len(nums)==1: return -1
        l,r=0,len(nums)-1
        point=0
        while l<=r:
            mid=(r+l)//2
            if r-l<1: 
                point=l
                break
            if nums[mid]>nums[r]:l=mid+1
            else: r=mid
            # print("l:",l,"r:",r)
        #print(nums[point])
        if target<=nums[-1]: l,r=point,len(nums)-1
        else:
            l,r=0,point-1

        while l<=r:
            mid=(l+r)//2
            if target==nums[mid]: return mid
            elif target<nums[mid]: r=mid-1
            else: l=mid+1
        return -1
        