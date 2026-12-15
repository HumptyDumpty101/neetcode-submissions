class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operands = ['+', '-', '*', '/']
        stack = deque()
        for item in tokens:
            if item in operands:
                right = stack.pop()
                left = stack.pop()
                
                if item == '+':
                    result = left + right
                elif item == '-':
                    result = left-right
                elif item == '*':
                    result = left*right
                elif item == '/':
                    result = int(left/right)
                stack.append(result)
            else:
                stack.append(int(item))
        
        return stack.pop()
        