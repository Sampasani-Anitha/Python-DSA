class Node:
    def __init__(self,data):
        self.data = data
        self.left = None
        self.right = None
class DLList:
    def __init__(self):
        self.head = self.tail = None

    # Insertion operation
    def insertAtFirst(self,data):
        n=Node(data)
        if self.head==None:
            self.head=self.tail=n
        else:
            n.right=self.head
            self.head.left=n
            self.head=n

    def insertAtLast(self, data):
        n=Node(data)
        if self.head==None:
            self.head=self.tail=n
        else:
            self.tail.right = n
            n.left = self.tail
            self.tail = n

    def insertAtPosition(self, data,pos):
        n=Node(data)
        if self.head==None:
            self.head=self.tail=n
        else:
            curr=prev=self.head
            for i in range(pos):
                prev=curr
                curr=curr.right
            prev.right=n
            n.left=prev
            n.right=curr
            curr.left=n

    # Delete operation
    def deleteAtFirst(self):
        if self.head == None:
            print("EMPTY LIST. DELETION IS NOT POSSIBLE !")
        else :
            temp=self.head
            self.head=self.head.right
            del temp
            self.head.left = None

    def deleteAtLast(self):
        if self.head == None:
            print("EMPTY LIST. DELETION IS NOT POSSIBLE !")
        else:
            temp=self.tail
            self.tail=self.tail.left
            del temp
            self.tail.right = None

    def deleteAtPosition(self,pos):
        if self.head == None:
            print("EMPTY LIST. DELETION IS NOT POSSIBLE !")
        else:
            prev = curr = next = self.head
            for i in range(pos):
                prev = curr
                curr = next
                next = next.right
            prev.right=next
            next.left=prev
            del curr

    # search operation
    def search(self,data):
        if self.head == None:
            print("EMPTY LIST !")
        else:
            temp=self.head
            while temp!=None:
                if temp.data==data:
                    print("Data Found")
                    break
                temp=temp.right
            else:
                print("Data not Found.")

    # Traverse operation
    def traverseHeadToTail(self):
        if self.head == None:
            print("EMPTY LIST !")
        else:
            temp = self.head
            while temp != None:
                print(temp.data,"<=>",end=" ")
                temp=temp.right
            print("Null")

    def traverseTailToHead(self):
        if self.head == None:
            print("EMPTY LIST !")
        else:
            temp = self.tail
            while temp != None:
                print(temp.data,"<=>",end=" ")
                temp=temp.left
            print("Null")

dl=DLList()
dl.insertAtFirst(10)
dl.insertAtLast(20)
dl.insertAtLast(30)
dl.insertAtLast(40)
dl.insertAtPosition(60,2)
dl.traverseHeadToTail()
dl.traverseTailToHead()
dl.search(50)
dl.search(60)