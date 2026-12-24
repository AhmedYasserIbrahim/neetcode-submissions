class Solution:
    def isPalindrome(self, s: str) -> bool:
        l1 = []
        for letter in list(s):
            if(letter.isalnum()):
                l1.append(letter.capitalize())
        l2 = l1[::-1]
        return l1==l2