class MinStack:

    def __init__(self):
        self.stack = []
        self.cur_min = float('inf')
        

    def push(self, val: int) -> None:
        if not self.stack:
            self.stack.append(0)
            self.cur_min = val
        else:
            self.stack.append(val - self.cur_min)
            if val < self.cur_min:
                self.cur_min = val

    def pop(self) -> None:
        if not self.stack:
            return

        res = self.stack.pop()

        if res < 0:
            self.cur_min = self.cur_min - res
        

    def top(self) -> int:
        top = self.stack[-1]
        if top > 0:
            return top + self.cur_min
        
        return self.cur_min
        

    def getMin(self) -> int:
        return self.cur_min
