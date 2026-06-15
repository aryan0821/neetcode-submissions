class Solution:
    def checkValidString(self, s: str) -> bool:
        left_stack = []
        star_stack = []
        for i in range(len(s)):
            if s[i] == '(':
                left_stack.append(i)
            elif s[i] == "*":
                star_stack.append(i)
            else:
                if len(left_stack) == 0:
                    if len(star_stack) == 0:
                        return False
                    else:
                        star_stack.pop()
                else:
                    left_stack.pop()
        while left_stack and star_stack:
            if left_stack.pop() > star_stack.pop():
                return False
        return not left_stack