class Solution:
    def findMin(self, nums: List[int]) -> int:
        l,r=0,len(nums)-1
        if nums[l]<nums[r]: return nums[0]
        while l<=r:
            if r-l<=1: return nums[r]
            mid=(r+l)//2
            if nums[mid]>nums[r]: l=mid
            else: r=mid
        