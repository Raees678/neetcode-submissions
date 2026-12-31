from functools import cache

class Solution:
    def equalSubstring(self, s: str, t: str, maxCost: int) -> int:
        diff = []
        for i in range(len(s)):
            diff.append(abs(ord(s[i]) - ord(t[i])))
        
        res = sum = i = 0
        for j in range(len(diff)):
            sum += diff[j]

            while sum > maxCost:
                sum -= diff[i]
                i += 1
            
            res = max(res, j - i + 1)
        
        return res
            
            


        
