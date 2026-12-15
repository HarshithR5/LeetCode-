class Solution:
    def isPalindrome(self, x: int) -> bool:
        is_pali=x
        xnum=0
        if x < 0 or (x%10 ==0 and x!=0):
            return False
        while is_pali > 0:
            rem=is_pali%10
            is_pali=is_pali//10
            xnum=xnum*10+rem
        if xnum==x:
            return True
        else:
            return False
