class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 2 != 0:
            return False

        close_to_open = {")":"(", "}":"{", "]":"["}

        stack = []

        for c in s:
            if c in close_to_open:
                if stack and close_to_open[c]  == stack.pop():
                    continue
                else:
                    return False
            stack.append(c)

        return len(stack) == 0