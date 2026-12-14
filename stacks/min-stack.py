class Min_stack:
    def __init__(self):
        self.stack=[]
    def push(self,val):
        if len(self.stack)==0:
            self.stack.append([val,val])
        else:
            mini=self.stack[-1][1]
            neW_min=min(mini,val)
            self.stack.append([val,neW_min])
    def pop(self):
        if len(self.stack)!=0:
            self.stack.pop()
    def top(self):
        if len(self.stack)==0:
            return None
        else:
            return self.stack[-1][0]
    def get_min(self):
        if len(self.stack)==0:
            return None
        return self.stack[-1][1]
s=Min_stack()
s.push(3)
s.push(5)
s.push(2)
s.push(1)
s.push(4)
print("min",s.get_min())
s.pop()
print("min",s.get_min())
print("top",s.top())