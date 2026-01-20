#root = start of the tree 
#node is a a item of 1 tingy :)
#parrent has child 
#child  has a parrent 
#leaf  a node with NO children :(
#edge a connection between 2 nodes 
class Node:
    def __init__(self,item):
        self.item = item
        self.left = None
        self.right = None

root = Node("a")
root.left = Node("b")
root.right = Node("c")
root.left.left = Node("d")
root.right.right = Node("e")
root.left.left.left = Node("f")
root.left.left.right = Node("h")
root.right.right.right = Node("g")

#traversal  
#preorder 
#   root - left - right 
def preorder(node):
    if node:
        print(node.item)#
        preorder(node.left)
        preorder(node.right)


preorder(root)


#inorder traversal
# left-root-right

def inorder(node):
    if node:
        inorder(node.left)
        print(node.item)
        inorder(node.right)


print("\n\n\n\n\n break \n\n\n\n")
inorder(root)







#post order !

# left-right-root

def post_order(node):
    if node:
        post_order(node.left)
        post_order(node.right)
        print(node.item)

print(" \n\n\n\n\n Break \n\n\n\n\n\n")
post_order(root)
