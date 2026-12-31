# 2 2 1 1 1 1

class Solution:
    def minOperations(self, nums: List[int], x: int) -> int:
        total = sum(nums)
        target = total - x

        running_total = i = 0
        res = float("inf")
        for j in range(len(nums)):
            running_total += nums[j]

            while running_total > target and i <= j:
                running_total -= nums[i]
                i += 1
            
            if running_total == target:
                res = min(res, len(nums) - j + i - 1)
        
        return res if res < float("inf") else -1
            
        
