class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        output=[]
        for i in range(0,len(nums)-2):
            target=-nums[i]
            l,r=i+1,len(nums)-1
            if i>0: prev=nums[i-1]
            
            while l<r:
                if i!=0:
                    if nums[i]==prev: break
                if nums[l]+nums[r]==target: 
                    output.append([nums[i],nums[l],nums[r]])
                    l,r=l+1,r-1
                    while l<r and nums[l]==nums[l-1]: l+=1
                    while l<r and nums[r]==nums[r+1]: r-=1
                if nums[l]+nums[r]<target: 
                    l+=1
                    continue
                if nums[l]+nums[r]>target: r-=1

            prev=nums[i]
            
        return output
        