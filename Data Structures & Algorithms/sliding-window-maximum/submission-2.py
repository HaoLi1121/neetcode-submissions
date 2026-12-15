class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        dq = deque()  # stores indices
        result = []

        for i, num in enumerate(nums):
            if dq and dq[0] < i - k + 1:
                dq.popleft()

        # remove smaller elements from the back
            while dq and nums[dq[-1]] <= num:
                dq.pop()

            dq.append(i)

            if i >= k - 1:
                result.append(nums[dq[0]])
        return result
        