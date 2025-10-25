class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class CLList:
    def __init__(self):
        self.head=None

    def insert(self,data):
        n=Node(data)
        if self.head==None:
            self.head=n
            n.next=self.head
        else:
            temp =self.head
            while temp.next!=self.head:
                temp=temp.next
            temp.next=n
            n.next=self.head
    def delete(self):
        if self.head==None:
           print("List is empty")
        else:
            temp=temp.next
            while(temp.next!=self.head):
                temp=temp.next
            


        
