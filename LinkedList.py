class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class Linkedlist:
    def __init__(self):
        self.head=None
    def InsertAtFirst(self,data):
        n=Node(data)
        if self.head==None:
            self.head=n
        else:
            n.next=self.head
            self.head=n

    def InsertAtLast(self,data):
        n=Node(data)
        if self.head==None:
            self.head=n
        else:
            temp=self.head
            while(temp.next!=None):temp=temp.next
            temp.next=n

    def InsertAtPosition(self,data,pos):
        n=Node(data)
        if self.head==None:
            self.head=n
        else:
            curr=self.head
            prev=curr
            for i in range(pos):
                prev=curr
                curr=curr.next
            prev.next=n
            n.next=curr
            
    def DeleteAtFirst(self,data):
          if self.head==None:
             print("List is Empty:Deletion is not possible ")
          else:
              temp=self.head
              self.head=self.head.next
              del temp
    def DeleteAtLast(self,data):
          if self.head==None:
             print("List is Empty:Deletion is not possible")
          else:
              prev=curr=self.head
              while(curr.next!=None):
                      prev=curr
                      curr=curr.next
              del curr
              prev.next=curr
    def DeleteAtposition(self,data,pos):
          if self.head==None:
             print("List is Empty:")   
          else:
               prev=curr=self.head
               curr=curr.next
               for i in range(pos):
                 prev=curr
                 curr=curr.next
               prev.next=curr.next
               del curr
    def Search(self,data):
        temp=self.head
        while temp!=None:
            if temp.data==data:
                  print("Data Found")
                  break
        else:
            print("Data Not found")
    def Traverse(self):
        if self.head==None:
             print("List is Empty:")  
        else:
            temp=self.head
            while temp!=None:
                print(temp.data,"=>",end=" ")
                temp=temp.next
l=Linkedlist()
l.InsertAtFirst(10)
l.InsertAtFirst(20)
l.InsertAtFirst(30)
l.InsertAtLast(40)
l.InsertAtPosition(50,2)
l.Traverse()

                


