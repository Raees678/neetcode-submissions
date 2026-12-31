class Solution:
    def minimumDifference(self, nums: List[int], k: int) -> int:
        nums.sort()
        print(nums)
        i = 0
        res = float("inf")
        for j in range(len(nums)):
            if j - i + 1 > k:
                i += 1
            
            if j - i + 1 == k:
                res = min(nums[j] - nums[i], res)
        
        return res
                



        