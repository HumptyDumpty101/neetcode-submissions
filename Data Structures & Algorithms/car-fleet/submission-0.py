class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pair = [(p,s) for p,s in zip(position, speed)]
        stack = deque()
        pair = sorted(pair)
        for p,s in pair:
            time = (target-p)/s
            while stack and time>=stack[-1]:
                stack.pop()
            stack.append(time)
        
        return len(stack)
                
        