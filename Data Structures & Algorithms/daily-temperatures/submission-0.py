class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        result = [0]*n
        stack = deque() 
        stack.append(0)
        for i in range(1, n):
            while stack and temperatures[stack[-1]]<temperatures[i]:
                lesser = stack.pop()
                result[lesser] = i - lesser 
            stack.append(i)
        
        return result
            
        