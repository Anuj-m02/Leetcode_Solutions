class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        n = len(nums)
        dp = [0]*n
        for i in range(n):
            dp[i] = nums[i]+dp[i-1]
        left = max(nums)
        right = dp[n-1]
        while left <= right :
            mid = (left)+(right-left)//2
            curr = 0
            count = 1
            for i in range(n):
                curr += nums[i]
                if curr > mid :
                    curr = nums[i]
                    count += 1
            if count > k :
                left = mid + 1
            else :
                right = mid-1
                ans = mid
        return ans
        

class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        n = len(nums)
        
        # Prefix sum array for O(1) range sum queries
        pref = [0] * (n + 1)
        for i in range(n):
            pref[i + 1] = pref[i] + nums[i]
            
        def get_sum(start: int, end: int) -> int:
            return pref[end + 1] - pref[start]

        memo = {}

        def dp(idx: int, cnt: int) -> int:
            # Base Case 1: Reached the end of the array
            if idx == n:
                return 0 if cnt == 0 else float('inf')
            
            # Base Case 2: Out of partitions to split
            if cnt == 0:
                return float('inf')

            state = (idx, cnt)
            if state in memo:
                return memo[state]

            ans = float('inf')

            # Loop over all possible endpoints 'i' for the current partition
            for i in range(idx, n - cnt + 1):
                first_part_sum = get_sum(idx, i)
                
                # Early Pruning: If the current sum already exceeds our current min answer, stop expanding
                if first_part_sum >= ans:
                    break

                # Recurse for the remaining array starting at i + 1 with cnt - 1 partitions left
                remaining_max_sum = dp(i + 1, cnt - 1)
                
                max_sub_sum = max(first_part_sum, remaining_max_sum)
                ans = min(ans, max_sub_sum)

            memo[state] = ans
            return ans

        # Start from index 0 with k partitions left
        return dp(0, k)