class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        i = 0
        res = []
        heap = []

        for j in range(len(nums)):
            heapq.heappush_max(heap, (nums[j], j))
            if j - i + 1 > k:
                i += 1
            
            while heap[0][1] < i:
                heapq.heappop_max(heap)
                
            if j - i + 1 == k:
                res.append(heap[0][0])
        
        return res
