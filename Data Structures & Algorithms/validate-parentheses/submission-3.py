class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        charMap = {')': '(', '}': '{', ']': '['}
        for char in s:
            if char in ('(', '{', '['):
                stack.append(char)
            else:
                if not stack or stack.pop() != charMap[char]:
                    return False
        if not stack:
            return True
        else:
            return False