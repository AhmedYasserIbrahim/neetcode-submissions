class Solution:
    def search(self, nums: List[int], target: int) -> int:
        r = len(nums) - 1
        l = 0
        mid = (r-l) // 2
        while(l<r):
            if (nums[mid] <= target <= nums[r]) or (nums[mid] > nums[r] and (target >= nums[mid] or target <= nums[r])):
                l = mid
            else:
                r = mid
            mid = (r-l) // 2 + l
            if(mid==l):
                break
        if(nums[l]==target):
            return l
        elif(nums[r] == target):
            return r
        else:
            return -1