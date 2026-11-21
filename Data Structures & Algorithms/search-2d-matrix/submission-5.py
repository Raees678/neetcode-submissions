class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:            
        low = 0
        high = len(matrix)
        
        while low < high:
            mid = (low + high) // 2
            if matrix[mid][0] > target:
                high = mid
            else:
                low = mid + 1
        
        if low == 0:
            return False
        row = low - 1

        low = 0
        high = len(matrix[row])

        while low < high:
            mid = (low + high) // 2
            if matrix[row][mid] >= target:
                high = mid
            else:
                low = mid + 1
        
        if low == len(matrix[row]) or matrix[row][low] != target:
            return False
        return True




