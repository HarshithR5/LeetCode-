class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        lb=self.lowerBound(nums,target)
        ub=self.upperBound(nums,target)
        if lb==-1 or nums[lb]!=target:
            return [-1,-1]
        else:
            return [lb,ub-1]


    def lowerBound(self,nums,target):
        n=len(nums)
        low=0
        high=n-1
        lb=-1
        while low<=high:
            mid=(low+high)//2
            if nums[mid]>=target:
                lb=mid
                high=mid-1
            else:
                low=mid+1
        return lb
        
    def upperBound(self,nums,target):
        n=len(nums)
        low=0
        high=n-1
        ub=n
        while low<=high:
            mid=(low+high)//2
            if nums[mid]>target:
                ub=mid
                high=mid-1
            else:
                low=mid+1
        return ub