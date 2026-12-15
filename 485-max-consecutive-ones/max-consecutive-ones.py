class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        count=0
        max_count=0
        i=0
        n=len(nums)
        while i<n:
            if nums[i]==1:
                count+=1
                max_count=max(max_count,count)
                i+=1
            else:
                max_count=max(max_count,count)
                count=0
                i+=1
        return max_count