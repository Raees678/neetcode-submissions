class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        i = 0
        res = []
        dq = deque()

        for j in range(len(nums)):
            while dq and nums[dq[-1]] < nums[j]:
                dq.pop()

            dq.append(j)

            if j - i + 1 > k:
                if dq[0] <= i:
                    dq.popleft()
                i += 1
                            
            if j - i + 1 == k:
                res.append(nums[dq[0]])

        return res
