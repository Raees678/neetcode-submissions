class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        i = 0
        chars_seen = defaultdict(int)
        res = 0
        for j in range(len(s)):
            chars_seen[s[j]] += 1
            while chars_seen[s[j]] > 1:
                chars_seen[s[i]] -= 1
                i += 1
            res = max(res, j - i + 1)
        
        return res
        

            


        