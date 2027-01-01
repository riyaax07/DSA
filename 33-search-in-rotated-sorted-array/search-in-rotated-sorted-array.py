class Solution:
    def search(self, nums: list[int], target: int) -> int:
        def findpivot(nums):
            low=0
            high=n-1
            while low<high:
                mid=(low+high)//2
                if nums[mid]>nums[high]:
                    low=mid+1
                else:
                    high=mid
            return high
        
        def binarysearch(l,r,nums,target):
            idx=-1
            while l<=r:
                mid=(l+r)//2
                if nums[mid]==target:
                    idx=mid
                    return idx
                elif nums[mid]>target:
                    r=mid-1
                else:
                    l=mid+1
            return idx
        
        n=len(nums)
        pivot=findpivot(nums)
        idx=binarysearch(0,pivot-1,nums,target)
        if idx!=-1:
            return idx
        idx=binarysearch(pivot,n-1,nums,target)
        return idx
            