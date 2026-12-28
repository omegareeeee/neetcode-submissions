class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for token in tokens:
            match token:
                case "+":
                    a = int(stack.pop() )
                    b = int(stack.pop() )
                    stack.append(a + b)
                case "-":
                    a = int(stack.pop() )
                    b = int(stack.pop() )
                    stack.append(b - a)
                case "*":
                    a = int(stack.pop() )
                    b = int(stack.pop() )
                    stack.append(b * a)

                case "/":
                    a = int(stack.pop() )
                    b = int(stack.pop() )
                    stack.append(b / a)
                case _:
                    stack.append(token)
        return int(stack.pop())
        