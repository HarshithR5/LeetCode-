class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        cad=None
        count=0
        for num in nums:
            if count==0:
                cad=num
            if num==cad:
                count+=1
            else:
                count-=1
        return cad