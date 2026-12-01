# class Solution:
#     def subArrayRanges(self, nums: List[int]) -> int:
#         n = len(nums)

#         def count(is_min) :
#             stack = []

#             left , right = [0]*n , [0]*n

#             for i in range(n):
#                 while stack and ((nums[stack[-1]] > nums[i]) if is_min else nums[stack[-1]] < nums[i]) :
#                     stack.pop()
#                 left[i] = i-stack[-1] if stack else i+1
#                 stack.append(i)
            
#             stack.clear()

#             for i in range(n-1,-1,-1):
#                 while stack and ((nums[stack[-1]] >= nums[i]) if is_min else nums[stack[-1]] <= nums[i]) :
#                     stack.pop()
#                 right[i] = stack[-1]-i if stack else n-i
#                 stack.append(i)
            
#             return sum(nums[i]*left[i]*right[i] for i in range(n))

#         total_max = count(False)
#         total_min = count(True)

#         return total_max - total_min


class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        answer = 0
        
        # Calculate sum of maximums
        stack = []
        for i in range(n):
            while stack and nums[stack[-1]] <= nums[i]:
                mid = stack.pop()
                left_bound = stack[-1] if stack else -1
                right_bound = i
                answer += nums[mid] * (mid - left_bound) * (right_bound - mid)
            stack.append(i)
        
        # Process remaining elements in the stack for maximums
        while stack:
            mid = stack.pop()
            left_bound = stack[-1] if stack else -1
            right_bound = n
            answer += nums[mid] * (mid - left_bound) * (right_bound - mid)
        
        # Calculate sum of minimums
        stack = []
        for i in range(n):
            while stack and nums[stack[-1]] >= nums[i]:
                mid = stack.pop()
                left_bound = stack[-1] if stack else -1
                right_bound = i
                answer -= nums[mid] * (mid - left_bound) * (right_bound - mid)
            stack.append(i)
        
        # Process remaining elements in the stack for minimums
        while stack:
            mid = stack.pop()
            left_bound = stack[-1] if stack else -1
            right_bound = n
            answer -= nums[mid] * (mid - left_bound) * (right_bound - mid)

        return answer