class Stack():
    def __init__(self,size):
        self.size = size
        self.stack = [None]*size
        self.top = -1

    
    def isempty(self):
        if self.size == -1:
            return True
        return False

    def isfull(self):
        if self.size == (self.size -1):
            return True
        return False


    def push(self,data):
        if self.isfull():
            raise ValueError ("Stack is Full")

        self.stack[self.top+1] = data
        self.top += 1

    def pop(self):
        if self.isempty():
            raise ValueError("Stack is Underflow")

        popvar = self.stack[self.top]
        self.stack[self.top] = None
        self.top -= 1
        return popvar

    def peek(self):
        return self.stack[self.top]

    def size_of(self):
        return self.top + 1



stack=Stack(5)
stack.push(10)
stack.push(10)
stack.push(10)
stack.pop()
stack.peek()
stack.size_of()






### []{} --> [{}]

d={')':'(',']':'[','}':'{'}
s= []
for i in st:
    if i in d.values():
        s.append(i)
    elif s[-1] == d[i]:
        del s[-1]
    else:
        return False
return s == []

        
        

    
