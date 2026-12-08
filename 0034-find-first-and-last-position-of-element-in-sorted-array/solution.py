class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        s,e=0,len(nums)-1
        res=[-1,-1]
        while s<=e:
            m=(s+e)//2
            if nums[m]==target:
                res[0]=m
                e=m-1
            elif nums[m]<target:
                s=m+1
            else:
                e=m-1
        s,e=0,len(nums)-1
        while s<=e:
            m=(s+e)//2
            if nums[m]==target:
                res[1]=m
                s=m+1
            elif nums[m]<target:
                s=m+1
            else:
                e=m-1
        return res
       
