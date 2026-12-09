class Solution:
    def search(self, nums: List[int], target: int) -> int:
        def binary_search(l, r, pred = lambda x: nums[x] >= target):
            if r < l:
                return r
            while l < r:
                mid = (l + r) // 2
                if pred(mid):
                    r = mid
                else:
                    l = mid + 1
            return l
        
        pivot = binary_search(0, len(nums), lambda x: nums[x] <= nums[-1])

        l = binary_search(0, pivot)
        if l < pivot and nums[l] == target:
            return l
        r = binary_search(pivot, len(nums) - 1)
        if r < len(nums) and nums[r] == target:
            return r
        return -1
        



