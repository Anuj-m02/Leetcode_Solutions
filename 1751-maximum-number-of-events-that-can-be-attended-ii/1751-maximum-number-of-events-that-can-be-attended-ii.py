class Solution:
    def maxValue(self, events: list[list[int]], k: int) -> int:
        n = len(events)

        events.sort(key = lambda x : x[0])
        starts = []
        for i in range(n) :
            starts.append(events[i][0])
        

        @lru_cache(maxsize=None)  
        def dp(indx , cnt) :
            if indx >= n or cnt == k :
                return 0
            

            # skip
            ans = dp(indx+1 , cnt)

            nxt_indx = bisect.bisect_right(starts , events[indx][1])
            ans = max(ans , events[indx][2] + dp(nxt_indx , cnt+1))

            return ans
        
        return dp(0,0)