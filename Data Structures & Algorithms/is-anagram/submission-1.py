class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_letters = list(s)
        t_letters = list(t)
        list1 = sorted(s_letters)
        list2 = sorted(t_letters)
        return list1==list2