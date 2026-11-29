from collections import defaultdict ,deque , Counter
import heapq
from functools import lru_cache
from sortedcontainers import SortedList

class DSU :
    def __init__(self , n) :
        self.parent = list(range(n))
        self.size = [1]*(n)
    
    def find(self , node) :
        if self.parent[node] != node :
            self.parent[node] = self.find(self.parent[node])
        
        return self.parent[node]
    
    def union(self , a , b):
        root_a , root_b = self.find(a) , self.find(b)
        if root_a == root_b :
            return False
        
        self.size[root_a] += self.size[root_b]
        self.parent[root_b] = root_a
        return True



class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        
        ans = []
        dsu = DSU(n)

        for u,v in requests :
            root_a , root_b = dsu.find(u) , dsu.find(v)

            chk = True
            for x,y in restrictions :
                rx = dsu.find(x)
                ry = dsu.find(y)
                if (rx == root_a and ry == root_b) or (rx == root_b and ry == root_a) :
                    chk = False
                    break
            
            if chk :
                dsu.union(root_a , root_b)
                ans.append(True)
            else :
                ans.append(False)
            # if [root_a , root_b] in restrictions or [root_b , root_a] in restrictions :
            #     ans.append(False)
            # else :
            #     res = dsu.union(u,v)
            #     ans.append(res)
        
        return ans

        # for u,v in restrictions :
        #     dsu.union(u,v)