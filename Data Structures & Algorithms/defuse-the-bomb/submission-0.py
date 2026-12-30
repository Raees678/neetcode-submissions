# 1 2 3 4 5 6
class Solution:
    def decrypt(self, code: List[int], k: int) -> List[int]:
        i = -abs(k)
        res = [0] * len(code)

        if k < 0:
            code.reverse()

        s = sum(code[i:]) if i != 0 else 0

        for j in range(len(code)):
            s += code[j]
            if j - i + 1 > abs(k):
                s -= code[i]
                i += 1
            
            if j - i + 1 == abs(k):
                res[i-1] = s

        if k < 0:
            res.reverse()

        return res
        


            
        
