class TreeNode:                  # blueprint for one tree node
  def __init__(self, data):      # runs when a new node is created
    self.data = data             # the value in this node
    self.left = None             # left child (none yet)
    self.right = None            # right child (none yet)

root = TreeNode('R')             # the top node of the tree
nodeA = TreeNode('A')            # create the other nodes,
nodeB = TreeNode('B')            # not connected yet
nodeC = TreeNode('C')
nodeD = TreeNode('D')
nodeE = TreeNode('E')
nodeF = TreeNode('F')
nodeG = TreeNode('G')

root.left = nodeA                # A is the left child of R
root.right = nodeB               # B is the right child of R

nodeA.left = nodeC               # C is the left child of A
nodeA.right = nodeD              # D is the right child of A

nodeB.left = nodeE               # E is the left child of B
nodeB.right = nodeF              # F is the right child of B

nodeF.left = nodeG               # G is the left child of F

# Test
print("root.right.left.data:", root.right.left.data)   # R -> B -> E