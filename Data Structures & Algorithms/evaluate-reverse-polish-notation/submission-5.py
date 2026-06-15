class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for i in range(len(tokens)):
            if tokens[i] not in ['+', '-', '*', '/']:
                stack.append(int(tokens[i]))

            else:
                op = tokens[i]
                num_1 = stack.pop()
                num_2 = stack.pop()

                if op == '+':
                    res = num_2 + num_1
                elif op == '-':
                    res = num_2 - num_1
                elif op == '*':
                    res = num_2 * num_1
                elif op == '/':
                    if num_2 == 0:
                        res = 0
                    else:
                        res = int(num_2 / num_1)
                
                stack.append(res)
        
        return stack.pop()