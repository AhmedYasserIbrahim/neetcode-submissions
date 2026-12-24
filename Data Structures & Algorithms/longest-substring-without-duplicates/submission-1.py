class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        unique = set()
        top = 0
        i = 0
        for j in range(len(s)):
            while s[j] in unique:
                unique.remove(s[i])
                i += 1
            unique.add(s[j])
            top = max(top, j - i + 1)
        return top