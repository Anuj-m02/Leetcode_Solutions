class Solution:
    def maxWeight(self, n: int, edges: List[List[int]], k: int, t: int) -> int:
        graph = defaultdict(list)
        for u,v,w in edges :
            graph[u].append((v,w))
        
        queue = deque([(node,0,0) for node in range(n)])
        max_res = -1
        visited = set()
        while queue :
            node , wt , cnt = queue.popleft()
            if cnt == k and wt < t :
                max_res = max(max_res , wt)
            for nei,w in graph[node] :
                next = (nei , wt+w , cnt+1)
                if next not in visited :
                    queue.append(next)
                    visited.add(next)
        return max_res 

