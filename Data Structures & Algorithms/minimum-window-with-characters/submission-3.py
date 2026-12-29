class Solution:
    def minWindow(self, s: str, t: str) -> str:
        i = 0
        s_counts = defaultdict(int)
        t_counts = Counter(t)

        def condition():
            for c in t_counts:
                if s_counts[c] < t_counts[c]:
                    return False

            return True

        res_i, res_j, res = 0, 0, float("inf")
        for j in range(len(s)):
            s_counts[s[j]] += 1
            while condition():
                if j - i + 1 < res:
                    res_i, res_j, res = i, j, j - i + 1

                s_counts[s[i]] -= 1
                i += 1
        
        return s[res_i:res_j+1] if res != float("inf") else ""

            
        