class RBT:
    def __init__(self):
        self.graph = {}
        self.root = None

graph = []
sorted_list = []

def get_min(tree):
    # go to the left
    current_node = tree.root
    while tree.graph[current_node][0] is not None:
        current_node = tree.graph[current_node][0]
    return current_node


def get_max(tree):
    # go to the right
    current_node = tree.root
    while tree.graph[current_node][1] is not None:
        current_node = tree.graph[current_node][1]
    return current_node

def inorder_traversal(node):
    # inorder Traversal
    if node:
        # Traverse left subtree
        inorder_traversal(tree.graph[node][0])

        # Visit node
        sorted_list.append(node)

        # traverse right subtree
        inorder_traversal(tree.graph[node][1])
    return sorted_list

def create_tree(words):
    for x in words:
        add(tree, x)
    return tree.graph

def add(tree, item):
    if tree.root is None:
        tree.root = item
        tree.graph[item] = [None, None]
        return

    current_node = tree.root
    graph = tree.graph

    while True:
        # if item is equal to the current node, move on to the next item
        if item == current_node:
            return
        # if item is less than current node, make item the left child
        if item < current_node:
            side = 0
        else:
            # if item is greater than current node, make item the right child
            side = 1
        #
        if graph[current_node][side] is None:
            graph[current_node][side] = item
            graph[item] = [None, None]
            return
        #
        else:
            current_node = graph[current_node][side]


tree = RBT()
words = ["beluga", "aardvark", "capybara", "rhinoceros", "mongoose", "giraffe", "bear", "koala", "kiwi", "lemur",
        "parrot", "dog", "bison", "gazelle", "zebra"]

print(create_tree(words))
print(f"Max: {get_max(tree)}")
print(f"Min: {get_min(tree)}")
print(inorder_traversal(tree.root))

