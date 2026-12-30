class Solution:
    def isValid(self, s: str) -> bool:
        open_brackets = '({['
        pairs = {
            ')': '(',
            '}': '{',
            ']': '['
        }
        stack = []
        for char in s:
            if char in open_brackets:
                stack.append(char)
            else:
                if not stack or stack[-1] != pairs[char]:
                    return False
                else:
                    stack.pop() 
        return True if len(stack) == 0 else False