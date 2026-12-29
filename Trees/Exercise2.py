class TreeNode:                      # blueprint for one tree node
  def __init__(self, data):          # runs when a new node is created
    self.data = data                 # the value in this node
    self.left = None                 # left child (none yet)
    self.right = None                # right child (none yet)

def inOrderTraversal(node):          # visits the tree starting at node
  if node is None:                   # no node here?
    return                           # go back (this stops the recursion)
  inOrderTraversal(node.left)        # 1. visit the whole left side
  print(node.data, end=", ")         # 2. print the current node
  inOrderTraversal(node.right)       # 3. visit the whole right side

root = TreeNode(13)                  # top node
node7 = TreeNode(7)                  # create the other nodes
node15 = TreeNode(15)
node3 = TreeNode(3)
node8 = TreeNode(8)
node14 = TreeNode(14)
node19 = TreeNode(19)
node18 = TreeNode(18)

root.left = node7                    # connect 13's children
root.right = node15

node7.left = node3                   # connect 7's children
node7.right = node8

node15.left = node14                 # connect 15's children
node15.right = node19

node19.left = node18                 # 19 has only a left child

# Traverse
inOrderTraversal(root)               # start from the top