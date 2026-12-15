class Solution:
    def isValid(self, s: str) -> bool:
        stack = deque()
        brackets = {'}':'{', ']':'[', ')':'('}

        for bracket in s:
            if bracket in brackets:
                if not stack:
                    return False
                last = stack.pop()
                if brackets[bracket] != last:
                    return False
            else:
                stack.append(bracket)
        if not stack:
            return True
        return False

        