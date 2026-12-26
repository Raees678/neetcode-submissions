from functools import cache

class Solution:
    def maxSumAfterPartitioning(self, arr: List[int], k: int) -> int:

        @cache
        def rec(i):
            if i >= len(arr):
                return 0
            
            res = 0
            for kk in range(1, k+1):
                maxVal = max(arr[i:i+kk]) if i+kk <= len(arr) else max(arr[i:])
                numEls = kk if i + kk <= len(arr) else len(arr) - i
                curr = maxVal * numEls + rec(i+kk)
                res = max(res, curr)                
            
            return res
        

        return rec(0)
        

        

            

        
