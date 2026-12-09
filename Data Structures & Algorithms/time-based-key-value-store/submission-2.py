class TimeMap:

    def __init__(self):
        self.items = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.items[key].append((timestamp, value))
        

    def get(self, key: str, timestamp: int) -> str:
        vals = self.items[key]
        l = 0
        r = len(vals)
        while l < r:
            mid = (l + r) // 2
            if vals[mid][0] > timestamp:
                r = mid
            else:
                l = mid + 1
        l -= 1
        if l >= 0:
            return vals[l][1]
        else:
            return ""
        
