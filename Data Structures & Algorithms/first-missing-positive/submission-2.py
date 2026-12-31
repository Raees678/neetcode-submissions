class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        for idx in range(len(nums)):
            if nums[idx] <= 0:
                nums[idx] = len(nums) + 1

        for num in nums:
            idx = abs(num) - 1
            if idx < 0 or idx >= len(nums):
                continue
            if nums[idx] > 0: nums[idx] *= -1
        
        for idx, num in enumerate(nums):
            if num > 0:
                return idx + 1
        
        return len(nums) + 1