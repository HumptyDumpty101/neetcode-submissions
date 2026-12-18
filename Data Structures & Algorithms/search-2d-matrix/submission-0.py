class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])
        total = m*n
        left = 0
        right = total-1

        while left<=right:
            mid = left + int((right-total)/2)
            i = mid//n
            j = mid%n
            element = matrix[i][j]
            if element == target:
                return True
            
            if element<target:
                left = mid+1
            else:
                right = mid-1
        
        return False
        