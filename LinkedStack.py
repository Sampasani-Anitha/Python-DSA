class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class Stack:
    def __init__(self):
        self.top=None
    def push(self,data):
        n=Node(data)
        if self.top==None:
            self.top=n
        else:
            n.next=self.top
            self.top=n
    def pop(self):
        if self.top==None:
            print("Stack is Empty")
        else:
            temp=self.top
            self.top=self.top.next
            del temp
    def peek(self):
        if self.top==None:
            print("Stack is Empty")
        else:
            return self.top.data

    def Display(self):
        if self.top==None:
            print("Stack is Empty nothing to display")
        else:
            temp=self.top
            while temp!=None:
                print(temp.data,"=>",end=" ")
                temp=temp.next
            print("Null")
            
s=Stack()
s.push(10)
s.push(20)
s.push(30)
s.push(40)
s.push(50)
s.Display()
print("Top element is:",s.peek())
s.pop()
s.Display()
