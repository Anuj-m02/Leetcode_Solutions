from functools import lru_cache
import heapq
from collections import defaultdict, deque

class Solution:
    def videoStitching(self, clips: List[List[int]], time: int) -> int:

        #(start,end) basis sort
        clips.sort()

        curr_end = 0
        farthest = 0
        cnt = 0
        i = 0
        n = len(clips)

        while curr_end < time :
            while i < n and clips[i][0] <= curr_end :
                farthest = max(farthest , clips[i][1])
                i += 1
            
            if farthest == curr_end :
                return -1
            
            cnt += 1
            curr_end = farthest
        
        return cnt


