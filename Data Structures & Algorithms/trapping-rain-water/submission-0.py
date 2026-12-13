class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        lMax = [0]*n
        rMax = [0]*n
        lMax[0] = 0
        rMax[-1] = 0
        for i in range(1, n):
            lMax[i] = max(lMax[i-1], height[i-1])
        for i in range(n-2, -1, -1):
            rMax[i] = max(rMax[i+1], height[i+1])
        
        total_water = 0
        for i in range(0, n):
            h = min(lMax[i], rMax[i])
            water = h - height[i]
            if water >0:
                total_water+=water
        
        return total_water
        