class  Stack:
    def __init__(self):
        self.a=[]
        self.top=-1
    def push(self,ele):
        self.a.append(ele)
        self.top=self.top+1
    def pop(self):
        if self.top==-1:
            print("Stack is empty")
        else:
            self.top-=1
            return self.a.pop()
    def peek(self):
        if self.top==-1:
            print("Stack is empty")
        else:
         return self.a[self.top]
    def display(self):
        if self.top==-1:
            print("Stack is empty")
        else:
            for ele in self.a:
                print(ele,end=" ")

s=Stack()
s.push(10)
s.push(20)
s.push(30)
s.push(40)
s.push(50)
print("poped element:",s.pop())
print("top of the element",s.peek())
print("Stack is:")
s.display()


