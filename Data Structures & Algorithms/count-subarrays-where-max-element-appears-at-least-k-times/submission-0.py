class Solution:
    def countSubarrays(self, nums: List[int], k: int) -> int:
        def count_subarrays(length):
            total_subarrays = 0
            num_subarrays = length
            l = 1
            while l <= length:
                total_subarrays += num_subarrays
                l += 1
                num_subarrays -= 1
            return total_subarrays
        

        total = count_subarrays(len(nums))
        el = max(Counter(nums))
        i = 0
        el_count = 0
        subarrays = 0
        for j in range(len(nums)):
            if nums[j] == el:
                el_count += 1
            while el_count >= k:
                if nums[i] == el:
                    el_count -= 1
                i += 1

            count = j - i + 1
            subarrays += count

        return total - subarrays
            


        

