import heapq


class Solution:
    def minGroups(self, intervals: list[list[int]]) -> int:
        intervals.sort(key=lambda interval: interval[0])
        min_heap: list[int] = []

        for left, right in intervals:
            if min_heap and min_heap[0] < left:
                heapq.heappop(min_heap)
            heapq.heappush(min_heap, right)

        return len(min_heap)