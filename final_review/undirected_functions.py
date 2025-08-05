graphdict = {}
filename = 'graph'

def create_graphdict():
    # get input from file
    with open(filename + '.txt') as inpt:
        for line in inpt:
            nodes = line.strip().split()

            # edge is only between one or two nodes
            assert len(nodes) == 1 or len(nodes) == 2

            # create empty node or return node as is
            neighbors = graphdict.setdefault(nodes[0], set())
            # if there is an edge, add to node
            if len(nodes) == 2:
                neighbors.add(nodes[1])
                otherneighbors = graphdict.setdefault(nodes[1], set())
                otherneighbors.add(nodes[0])

# determines if node1 and node2 are joined by an edge
def neighbors(graphdict, node1, node2):
    return node2 in graphdict.setdefault(node1, set())

# returns number of nodes in the graph
def nnodes(graphdict):
    return len(graphdict)

# returns number of edges in the graph
def nedges(graphdict):
    nedges = 0
    for nodes in graphdict:
        for edges in graphdict.setdefault(nodes, set()):
            nedges += 1
    return nedges

create_graphdict()
print(graphdict)

node1 = 'a'
node2 = 'b'
print(f"{node1} and {node2} are joined by an edge: {neighbors(graphdict, node1, node2)}")
node1 = 'a'
node2 = 'c'
print(f"{node1} and {node2} are joined by an edge: {neighbors(graphdict, node1, node2)}")

print(f"Number of node in graphdict: {nnodes(graphdict)}")

print(f"Number of edges in graphdict: {nedges(graphdict)}")