class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        i = 0
        s1_counts = dict(Counter(s1))
        s2_counts = defaultdict(int)

        def condition():
            for c in s1_counts:
                if s2_counts[c] < s1_counts[c]:
                    return False
            
            return True


        for j in range(len(s2)):
            s2_counts[s2[j]] += 1

            if j - i + 1 > len(s1):
                s2_counts[s2[i]] -= 1
                i += 1

            if condition():
                return True
        
        return False

