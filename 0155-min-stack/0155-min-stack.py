class MinStack:

    def __init__(self):
        self.st=[]
        self.minstack=[]
    def push(self, value: int) -> None:
        self.st.append(value)
        if not self.minstack:
            self.minstack.append(value)
        else:
            val=min(self.minstack[-1],self.st[-1])
            self.minstack.append(val)        
    def pop(self) -> None:
        self.st.pop()
        self.minstack.pop()
    def top(self) -> int:
        return self.st[-1]

    def getMin(self) -> int:
        return self.minstack[-1]


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()