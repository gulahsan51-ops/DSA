class TreeNode:
  def __init__(self, data):
    self.data = data
    self.left = None
    self.right = None

def inOrderTraversal(node):
  if node is None:
    return
  inOrderTraversal(node.left)
  print(node.data, end=", ")
  inOrderTraversal(node.right)

def minValueNode(node):              # smallest value = leftmost node
  current = node
  while current.left:
    current = current.left
  return current

def delete(node, data):
  if not node:
    return None

  if data < node.data:
    node.left = delete(node.left, data)
  elif data > node.data:
    node.right = delete(node.right, data)
  else:
    if not node.left:                # no child or only right child
      return node.right
    elif not node.right:             # only left child
      return node.left

    node.data = minValueNode(node.right).data       # copy successor
    node.right = delete(node.right, node.data)      # delete successor

  return node

# Build the tree FIRST
root = TreeNode(13)
node7 = TreeNode(7)
node15 = TreeNode(15)
node3 = TreeNode(3)
node8 = TreeNode(8)
node14 = TreeNode(14)
node19 = TreeNode(19)
node18 = TreeNode(18)

root.left = node7
root.right = node15
node7.left = node3
node7.right = node8
node15.left = node14
node15.right = node19
node19.left = node18

print("Before: ", end="")
inOrderTraversal(root)

root = delete(root, 15)              # THEN delete

print("\nAfter:  ", end="")
inOrderTraversal(root)                