class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        n = len(piles)
        maxi = max(piles)
        def hrs(piles,time):
            total = 0
            for i in range(n):
                total += math.ceil(piles[i]/time)
            return total
        low = 1
        high = maxi
        while low<=high :
            mid = (low+high)//2
            check = hrs(piles,mid)
            if check <= h :
                high = mid-1
            else :
                low = mid + 1
        return low