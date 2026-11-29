class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        if not nums :
            return [-1,-1]
        n = len(nums)
        low = 0
        indx = -1
        high = n-1
        res = [-1,-1]
        while low <= high :
            mid = (low+high)//2
            if nums[mid] <= target :
                low = mid + 1
                if nums[mid] == target :
                    res[-1] = mid
            elif nums[mid] > target :
                high = mid - 1
        low = 0
        high = n-1
        while low <= high :
            mid = (low+high)//2
            if nums[mid] < target :
                low = mid + 1
            elif nums[mid] >= target :
                high = mid - 1
                if nums[mid] == target :
                    res[0] = mid
        return res



