class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False
        else:
            temp = x
            rev = 0
            while temp != 0:
                r = temp % 10
                temp = temp // 10
                rev = rev * 10 + r

            return x == rev       