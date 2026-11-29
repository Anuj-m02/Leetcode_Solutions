class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        n = len(nums)
        low = 1
        high = n-2
        if n == 1 :
            return 0
        if nums[0]>nums[1]:
            return 0
        if nums[n-1]>nums[n-2]:
            return n-1
        while low<=high :
            mid = (low+high)//2
            if mid >= 1 and mid <= n-1 :
                if nums[mid-1]<nums[mid] and nums[mid+1]<nums[mid] :
                    return mid
            if nums[mid] > nums[mid-1]:
                low = mid + 1
            else :
                high = mid - 1
        
