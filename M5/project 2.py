# import necessary libraries
import random as rd

# create a class for the nodes in the tree
class Node:
    def __init__(self, value):
        self.value = value
        # initialize left and right children
        self.left = None
        self.right = None

# initialize a binary search tree containing various methods 
class BinarySearchTree:
    def __init__(self):
        self.root = None
    
    # create a method for inserting values into the tree
    def insert(self, value):
        # first check if the tree is emtpy to place a root node
        if self.root is None:
            self.root = Node(value)
        # if the tree is not empty, look for a positon for a new node
        else:
            current = self.root
            # create a loop to find the right position for the new node
            while True:
                # checks if left side fo tree is empty, then if the values is less than the current node
                if value < current.value:
                    if current.left is None:
                        current.left = Node(value)
                        break
                    current = current.left
                # checks if right side of tree is empty, then if the value is less than the current node
                else:
                    if current.right is None:
                        current.right = Node(value)
                        break
                    current = current.right

    # create an initial method for deleting a node from the tree that calls the helper method for deleting a node
    def delete(self, value):
        self.root = self._delete(self.root, value)

    # create a helper method for deleting a node from the tree
    def _delete(self, node, value):
        if node is None:
            return node
        # if the value to be deleted is less than the current node, then left side of the tree is searched
        if value < node.value:
            node.left = self._delete(node.left, value)
        # if the value to be deleted is greater than the current node, then right side of the tree is searched
        elif value > node.value:
            node.right = self._delete(node.right, value)
        # if the value is equal to the current node, then the node is deleted, checks for boht sides
        else:
            if node.left is None:
                return node.right
            elif node.right is None:
                return node.left
            # if the node has two children, then the minimum value node in the right subtree is found using the min_value_node method
            min_val = self.min_value_node(node.right)
            # replace current node with minimum value
            node.value = min_val.value
            # then delete the minimumm value from right side
            node.right = self._delete(node.right, min_val.value)

        return node

    # create a method for finding the minimum value node in the tree
    def min_value_node(self, node):
        current = node
        # loop through left side of the tree to find the minimum value
        while current.left is not None:
            current = current.left
        return current

    # create a method for searching for a value in the tree
    def search(self, value):
        current = self.root
        # loop through the tree to find the value that equals the value being searched for
        while current is not None:
            if value == current.value:
                return current
            elif value < current.value:
                current = current.left
            else:
                current = current.right
        return None
    
    # create a method to show elements in the tree in order
    def in_order_traversal(self):
        # initialize an empty list for the results and a stack to keep track of the nodes
        result = []
        stack = []
        current = self.root
        # loop through tree to find the elements in order
        while stack or current:
            # if the current node is not empty, then the left side of the tree is searched
            if current:
                stack.append(current)
                current = current.left
            # if the current node is empty, then the right side of the tree is searched
            else:
                current = stack.pop()
                result.append(current.value)
                current = current.right
        return result
    
    # create a method to show elements in the tree in pre-order
    def pre_order_traversal(self):
        # initialize an empty list for the results and a stack (with the root this time) to keep track of the nodes
        result = []
        stack = [self.root]
        # loops as long as the stack isnt empty & pops the top
        while stack:
            current = stack.pop()
            # if the current node is not empty, then append the values of current, right and left nodes
            if current:
                result.append(current.value)
                stack.append(current.right)
                stack.append(current.left)
        return result
    
    # create a method to show elements in the tree in post-order
    def post_order_traversal(self):\
        # initialize an empty list for the results and a stack (with the root & visiting indicator) to keep track of the nodes
        result = []
        stack = [(self.root, False)]
        # loops as long as the stack isnt empty & pops the top
        while stack:
            current, visited = stack.pop()
            # if the current node is not empty, then append values of left, right and current nodes
            if current:
                if visited:
                    result.append(current.value)
                # if the current node is not visited, then append values of the current, right, and left nodes
                else:
                    stack.append((current, True))
                    stack.append((current.right, False))
                    stack.append((current.left, False))
        return result

    # create a method to find the height of the tree
    def height(self):
        # create a helper method to find the height of the tree
        def _height(node):
            # if the node is empty then the height must be 0
            if node is None:
                return 0
            # if the node isnt empty then the height is the max of the left and right sides of the tree
            else:
                left_height = _height(node.left)
                right_height = _height(node.right)
                return max(left_height, right_height) + 1
        return _height(self.root)
    
    # create a list of 64 random numbers 
rand_list = [rd.randint(0, 128) for i in range(64)]

# insert each integer into the binary search tree, then print the tree height
bst = BinarySearchTree()
for i in rand_list:
    bst.insert(i)
print("Height of the tree:", bst.height())

# search for first, middle, and last values in the BST
first_val = rand_list[0]
mid_val = rand_list[len(rand_list) // 2]
last_val = rand_list[-1]
print("First value:", bst.search(first_val).value)
print("Middle value:", bst.search(mid_val).value)
print("Last value:", bst.search(last_val).value)

# find results of the in-order, pre-order, and post-order traversals
print("In-order traversal:", bst.in_order_traversal())
print("Pre-order traversal:", bst.pre_order_traversal())
print("Post-order traversal:", bst.post_order_traversal())

# Delete first, middle, and last values from BST and print the tree's height and the in-order traversal
bst.delete(first_val)
bst.delete(mid_val)
bst.delete(last_val)
print("Height after deleting the first, middle and last value:", bst.height())
print("In-order traversal after deleting the first, middle and last value:", bst.in_order_traversal())

# show the final height of the tree 
print("Final height of the tree:", bst.height())

# Generate 256 unique random integers within [1, 512], 128 integers within [1, 256] & 64 integers within [1, 128]
rand_list_256 = [rd.randint(0, 512) for i in range(256)]
rand_list_128 = [rd.randint(0, 256) for i in range(128)]
rand_list_64 = [rd.randint(0, 128) for i in range(64)]

# create a list of ascending numbers
asc_list_64 = [i for i in range(1, 65)]
asc_list_128 = [i for i in range(1, 129)]
asc_list_256 = [i for i in range(1, 257)]

# create function to test and print tree height and structure
def test_bst(data_list, description):
    bst = BinarySearchTree()
    for i in data_list:
        bst.insert(i)
    print(f"Height of the tree with {description}: {bst.height()}")
    print(f"In-order traversal with {description}: {bst.in_order_traversal()}")
    print()

# test with ascending sequences (worst-case scenario)
print("Testing with ascending sequences (worst-case scenario):")
test_bst(asc_list_64, "ascending sequence of 64 numbers")
test_bst(asc_list_128, "ascending sequence of 128 numbers")
test_bst(asc_list_256, "ascending sequence of 256 numbers")

# test with random sequences (average-case scenario)
print("Testing with random sequences (average-case scenario):")
test_bst(rand_list_64, "random sequence of 64 numbers")
test_bst(rand_list_128, "random sequence of 128 numbers")
test_bst(rand_list_256, "random sequence of 256 numbers")