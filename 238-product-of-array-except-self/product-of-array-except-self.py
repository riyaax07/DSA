class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        result=[1]*len(nums)
        p=1
        s=1

        for i in range(len(nums)):
            result[i]=p
            p*=nums[i]
        
        for j in range(len(nums)-1,-1,-1):
            result[j]*=s
            s*=nums[j]
        
        return result





        