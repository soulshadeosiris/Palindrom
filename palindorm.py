class Solution:
    def isPalindrome(self, x: int) -> bool:
        pal_x = str(x)[::-1]

        if pal_x == str(x):
            return True
        return False