class Node:
    def __init__(self,data):
        self.data=data
        self.right=None
        self.left=None
class BST:
    def __init__(self):
       self.root=None

    def Insert(self,data):
        n=Node(data)
        if self.root==None:
            self.root=n
        else:
            parent=child=self.root
            while child!=None:
                if data<child.data:
                    parent=child
                    child=child.left
                else:
                    parent=child
                    child=child.right
            if data<parent.data:
                parent.left=n
            else:
                parent.right=n
    def inorder(self,root):
       if root!=None:
            self.inorder(root.left)
            print(root.data,end=" ")
            self.inorder(root.right)


b=BST()
b.Insert(20)
b.Insert(30)
b.Insert(50)
b.inorder(b.root)

            
