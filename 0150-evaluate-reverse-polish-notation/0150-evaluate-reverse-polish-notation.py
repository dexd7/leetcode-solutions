class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        RPN_stack = []
        valid_ops = {'+': lambda a, b: a+b,
        '-': lambda a, b: a-b,
        '*': lambda a, b: a * b,
        '/': lambda a, b: int(a/b)}
        for token in tokens:
            if token not in valid_ops:
                RPN_stack.append(int(token))
            else:
                b, a = RPN_stack.pop(), RPN_stack.pop()
                RPN_stack.append(valid_ops[token](a,b))
        return RPN_stack[-1]
             
