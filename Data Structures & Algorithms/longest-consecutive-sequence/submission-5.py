class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if(len(nums)<2):
            return len(nums)
        s = set(nums)
        top=1
        for num in s:
            if num - 1 in s:
                continue
            curr = num + 1
            while curr in s:
                curr += 1
            top = max(top, curr - num)
        return top