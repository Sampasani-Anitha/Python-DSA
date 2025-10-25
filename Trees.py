class Node:
   def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None
def inorder(root):
        if root!=None:
            inorder(root.left)
            print(root.data,end=" ")
            inorder(root.right)
def preorder(root):
     if root!=None:
          print(root.data,end=" ")
          preorder(root.left)
          preorder(root.right)
def postorder(root):
     if root!=None:
          postorder(root.left)
          postorder(root.right)
          print(root.data,end=" ")

root=Node("A")
root.left=Node("B")
root.right=Node("C")
root.left.left=Node("D")
root.left.right=Node("E")
root.right.left=Node("F")
root.right.right=Node("G")
inorder(root)
print('\n')
preorder(root)
print('\n')
postorder(root)




