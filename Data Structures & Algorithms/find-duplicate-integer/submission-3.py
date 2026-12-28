class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        for start in range(len(nums)):
            curr = start
            if nums[curr] == 0:
                continue
            
            slow = fast = curr
            while fast < len(nums) and nums[fast] < len(nums):
                slow = nums[slow]
                fast = nums[nums[fast]]

                if slow == fast:
                    slow = start
                    while slow != fast:
                        slow = nums[slow]
                        fast = nums[fast]
                    
                    return slow

            
        






