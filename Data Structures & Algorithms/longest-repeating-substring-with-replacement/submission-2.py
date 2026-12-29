class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        def ctoi(c):
            return ord(c) - ord('A')

        def condition():
            total = sum(counter)
            largest = max(counter)
            return (total - largest) > k

        counter = [0] * 26
        i = 0
        res = 0
        for j in range(len(s)):
            counter[ctoi(s[j])] += 1
            while condition():
                counter[ctoi(s[i])] -= 1
                i += 1

            res = max(res, j - i + 1)
        
        return res

