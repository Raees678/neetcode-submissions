class Solution:
    def search(self, nums: List[int], target: int) -> int:
        def binary_search(l, r, pred = lambda x: nums[x] >= target):
            while l < r:
                mid = (l + r) // 2
                if pred(mid):
                    r = mid
                else:
                    l = mid + 1
            return l
        
        pivot = binary_search(0, len(nums) - 1, lambda x: nums[x] <= nums[-1])
        print(pivot)
        l = binary_search(0, pivot - 1)
        if l < pivot and nums[l] == target:
            return l
        r = binary_search(pivot, len(nums) - 1)
        if r < len(nums) and nums[r] == target:
            return r
        return -1
        



