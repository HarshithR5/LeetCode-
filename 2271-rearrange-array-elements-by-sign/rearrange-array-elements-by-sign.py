class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        n=len(nums)
        new_array=[0]*n
        pos=0
        neg=1
        for i in range(n):
            if nums[i]>=0:
                new_array[pos]=nums[i]
                pos+=2
            else:
                new_array[neg]=nums[i] 
                neg+=2
        return new_array       