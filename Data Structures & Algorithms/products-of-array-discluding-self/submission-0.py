class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        out = [1] * len(nums)
        prefix = 1
        for i in range(1, len(out)):
            prefix *= nums[i-1]
            out[i] = prefix
        prefix = 1
        for i in range(len(out)-2, -1, -1):
            prefix*=nums[i+1]
            out[i]*=prefix
        return out