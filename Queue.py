class Queue:
    def __init__(self):
        self.a=[]
        self.front=-1
        self.rear=-1
    def enqueue(self,element):
        self.a.append(element)
        self.rear+=1
    def dequeue(self):
        if self.front==self.rear:
            print("Queue is empty")
        else:
            self.front+=1
            return self.a.pop(0)
    def display(self):
        if self.front==self.rear:
            print("Queue is empty")
        else:
            for ele in self.a:
                print(ele)
q=Queue()
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)
q.enqueue(40)
q.enqueue(50)
q.enqueue(60)
q.display()
print("removed elements:",q.dequeue())
print("removed elements:",q.dequeue())
q.display()


            
            