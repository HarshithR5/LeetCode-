class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        max_sum=float("-inf")
        total=0
        for i in range(len(nums)):
            total=total+nums[i]
            max_sum=max(max_sum,total)
            if total<0:
                total=0
        return max_sum
        