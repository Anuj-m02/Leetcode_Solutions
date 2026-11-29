class Solution:
    def minDays(self, arr: List[int], m: int, k: int) -> int:
        def possible(arr,day,m,k):
            count = 0
            bq = 0
            for i in range(len(arr)):
                if arr[i] <= day :
                    count += 1
                else :
                    bq += (count//k)
                    count = 0
            bq += (count//k)
            if bq >= m :
                return True
            else :
                return False
        n = len(arr)
        mini = min(arr)
        maxi = max(arr)
        if n < m*k :
            return -1
        while mini<=maxi :
            day = (mini+maxi)//2
            if possible(arr,day,m,k):
                maxi = day-1
            else :
                mini = day+1
        return mini
