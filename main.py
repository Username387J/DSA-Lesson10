#BST-Binary Search Tree
class TreeNode:
    def __init__(self,x):
        self.data=x
        self.left=None
        self.right=None

def InorderTraversal(root):
    if root:
        if root.left:
            InorderTraversal(root.left)
        print(root.data)
        if root.right:
            InorderTraversal(root.right)
        
def Insert(root,k):
    if root== None:
        return TreeNode(k)
    if k<root.data:
        root.left=Insert(root.left,k)
    else:
        root.right=Insert(root.right,k)
    return root
#look for number and check if number < or > than parent
def Search(root,key):
    if root.data==key:
        return root
    elif key<root.data and root.left is not None:
        return Search(root.left,key)
    elif key>root.data and root.right is not None:
        return Search(root.right,key)
    else:
        #-1 mean key does not exist
        return -1
    
n=int(input("Enter the number of elements you want for the tree: "))
root=None

for i in range (n):
    x= int(input("Enter the node value -"))
    root=Insert(root,x)

InorderTraversal(root)
key=int(input("What number do you want to search? "))
keyNode=Search(root,key)


if keyNode == -1:
    print("Key does not exist in the tree")
else:
    print("Key exists", keyNode.data)













