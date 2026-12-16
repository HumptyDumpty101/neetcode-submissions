class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        max_area = 0
        n = len(heights)

        for i in range(n+1):
            curr_height = heights[i] if i < len(heights) else 0

            while stack and curr_height<heights[stack[-1]]:
                height = heights[stack.pop()]

                if stack:
                    width = i - stack[-1] - 1
                else:
                    width = i
                
                area = height*width
                max_area = max(max_area, area)
            stack.append(i)
        
        return max_area
        