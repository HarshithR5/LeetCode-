class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        count=0
        max_count=0
        n=len(nums)
        for i in range(n):
            if nums[i]==1:
                count+=1
            else:
                max_count=max(max_count,count)
                count=0
        return max(max_count,count)