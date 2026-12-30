#AVL Tree
class TreeNode:
  def __init__(self, data):
    self.data = data                 # value in this node
    self.left = None                 # left child
    self.right = None                # right child
    self.height = 1                  # a new node has height 1 here

def getHeight(node):                 # height of a node
  if not node:
    return 0                         # empty spot has height 0
  return node.height

def getBalance(node):                # left height minus right height
  if not node:
    return 0
  return getHeight(node.left) - getHeight(node.right)

def rightRotate(y):                  # used when the left side is too tall
  print('Rotate right on node',y.data)
  x = y.left                         # x will move up
  T2 = x.right                       # save x's right subtree
  x.right = y                        # y moves down to x's right
  y.left = T2                        # give the saved subtree to y
  y.height = 1 + max(getHeight(y.left), getHeight(y.right))  # update lower first
  x.height = 1 + max(getHeight(x.left), getHeight(x.right))
  return x                           # x is the new top

def leftRotate(x):                   # mirror image: right side too tall
  print('Rotate left on node',x.data)
  y = x.right                        # y will move up
  T2 = y.left                        # save y's left subtree
  y.left = x                         # x moves down to y's left
  x.right = T2                       # give the saved subtree to x
  x.height = 1 + max(getHeight(x.left), getHeight(x.right))
  y.height = 1 + max(getHeight(y.left), getHeight(y.right))
  return y                           # y is the new top

def insert(node, data):
  if not node:                       # found an empty spot
    return TreeNode(data)

  if data < node.data:               # smaller goes left
    node.left = insert(node.left, data)
  elif data > node.data:             # bigger goes right
    node.right = insert(node.right, data)
                                     # duplicates are ignored

  # Update the balance factor and balance the tree
  node.height = 1 + max(getHeight(node.left), getHeight(node.right))
  balance = getBalance(node)         # more than 1 or less than -1 is unbalanced

  # Left Left
  if balance > 1 and getBalance(node.left) >= 0:
    return rightRotate(node)

  # Left Right
  if balance > 1 and getBalance(node.left) < 0:
    node.left = leftRotate(node.left)      # fix the child first
    return rightRotate(node)

  # Right Right
  if balance < -1 and getBalance(node.right) <= 0:
    return leftRotate(node)

  # Right Left
  if balance < -1 and getBalance(node.right) > 0:
    node.right = rightRotate(node.right)   # fix the child first
    return leftRotate(node)

  return node                        # already balanced

def inOrderTraversal(node):          # left, node, right
  if node is None:
    return
  inOrderTraversal(node.left)
  print(node.data, end=", ")
  inOrderTraversal(node.right)

# Inserting nodes
root = None                          # start with an empty tree
letters = ['C', 'B', 'E', 'A', 'D', 'H', 'G', 'F']
for letter in letters:
  root = insert(root, letter)        # the root can change after rotation

inOrderTraversal(root)               # prints in alphabetical order