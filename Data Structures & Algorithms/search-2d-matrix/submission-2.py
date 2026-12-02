class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m=len(matrix)
        n=len(matrix[0])
        row=0
        for i in range(m-1):
            if matrix[i][n-1]<target<=matrix[i+1][n-1]:
                row=i+1
                break
        nums=matrix[row]
        l=0
        r=n-1
        while l<=r:
            mid=(l+r)//2
            if target==nums[mid]: return True
            elif target<nums[mid]: r=mid-1
            else: l=mid+1
        return False


        