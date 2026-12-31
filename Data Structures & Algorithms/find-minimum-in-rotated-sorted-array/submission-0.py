class Solution:
    def findMin(self, nums: List[int]) -> int:
        if len(nums) <= 2:
            return min(nums)
        R = len(nums) - 1
        L = 0
        mid = (R-L) // 2
        if (nums[R] <= nums[mid]):
            return self.findMin(nums[mid:])
        else:
            return self.findMin(nums[:mid+1])