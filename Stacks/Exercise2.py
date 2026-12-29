class Node:                          # one box in the linked list
  def __init__(self, value):         # runs when a new node is created
    self.value = value               # the data in this node
    self.next = None                 # link to the node below (none yet)

class Stack:
  def __init__(self):                # create an empty stack
    self.head = None                 # head = top of the stack
    self.size = 0                    # number of items

  def push(self, value):             # add an item on top
    new_node = Node(value)           # create the new node
    if self.head:                    # if the stack is not empty
      new_node.next = self.head      # point the new node to the old top
    self.head = new_node             # the new node is now the top
    self.size += 1                   # count goes up

  def pop(self):                     # remove and return the top item
    if self.isEmpty():               # nothing to remove?
      return "Stack is empty"
    popped_node = self.head          # remember the top node
    self.head = self.head.next       # the node below becomes the top
    self.size -= 1                   # count goes down
    return popped_node.value         # give back the removed value

  def peek(self):                    # look at the top without removing it
    if self.isEmpty():
      return "Stack is empty"
    return self.head.value

  def isEmpty(self):                 # True if there are no items
    return self.size == 0

  def stackSize(self):               # how many items there are
    return self.size

  def traverseAndPrint(self):        # print from top to bottom
    currentNode = self.head          # start at the top
    while currentNode:               # continue until None
      print(currentNode.value, end=" -> ")   # stay on the same line
      currentNode = currentNode.next         # move to the next node
    print()                          # go to a new line

myStack = Stack()                    # make an empty stack
myStack.push('A')                    # A
myStack.push('B')                    # B -> A
myStack.push('C')                    # C -> B -> A

print("LinkedList: ", end="")
myStack.traverseAndPrint()           # show all items
print("Peek: ", myStack.peek())      # see the top
print("Pop: ", myStack.pop())        # remove the top
print("LinkedList after Pop: ", end="")
myStack.traverseAndPrint()           # show what's left
print("isEmpty: ", myStack.isEmpty())
print("Size: ", myStack.stackSize())