class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        def f(n,weights,cap):
            days = 0
            total = 0
            for i in range(n):
                if total + weights[i] > cap :
                    days += 1
                    total = weights[i]
                else :
                    total += weights[i]
            return days+1
        n = len(weights)
        maxi = max(weights)
        low = maxi
        high = sum(weights)
        while low<=high :
            mid = (low+high)//2
            if f(n,weights,mid) > days :
                low = mid + 1
            else :
                high = mid-1
        return low
        
