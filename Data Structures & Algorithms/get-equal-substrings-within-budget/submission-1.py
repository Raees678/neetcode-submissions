from functools import cache

class Solution:
    def equalSubstring(self, s: str, t: str, maxCost: int) -> int:
        res = sum = i = 0
        for j in range(len(s)):
            sum += abs(ord(s[j]) - ord(t[j]))

            while sum > maxCost:
                sum -= abs(ord(s[i]) - ord(t[i]))
                i += 1
            
            res = max(res, j - i + 1)
        
        return res