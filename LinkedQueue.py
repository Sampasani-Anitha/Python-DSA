class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class LinkedQueue:
    def __init__(self):
        self.front=None
        self.rear=None
    def EnQueue(self,data):
        n=Node(data)
        if self.front==None:
            self.front=self.rear=n
        else:
            self.rear.next=n
            self.rear=n
    def Dequeue(self):
        if self.front==None:
            print("Queue is Empty:")
        else:
            temp=self.front
            self.front=self.front.next
            del temp
    def Display(self):
        if self.front==None:
            print("Queue is Empty:")
        else:
            temp=self.front
            while temp!=None:
                print(temp.data,"=>",end=" ")
                temp=temp.next
            print("Null")
s=LinkedQueue()
s.EnQueue(10)
s.EnQueue(20)
s.EnQueue(30)
s.EnQueue(40)
s.EnQueue(50)
s.Display()
s.Dequeue()
s.Display()

            
