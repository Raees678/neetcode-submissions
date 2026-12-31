class Solution:
    def minimumDifference(self, nums: List[int], k: int) -> int:
        nums.sort()
        print(nums)
        i = 0
        max_deque = deque()
        min_deque = deque()

        res = float("inf")

        for j in range(len(nums)):
            while max_deque and max_deque[-1][0] < nums[j]:
                max_deque.pop()
            max_deque.append((nums[j], j))

            while min_deque and min_deque[-1][0] > nums[j]:
                min_deque.pop()
            min_deque.append((nums[j], j))

            if j - i + 1 > k:
                if max_deque and max_deque[0][1] == i:
                    max_deque.popleft()
                if min_deque and min_deque[0][1] == i:
                    min_deque.popleft()

                i += 1
            
            if j - i + 1 == k:
                res = min(res, max_deque[0][0] - min_deque[0][0])
                
        return res
                
                



        