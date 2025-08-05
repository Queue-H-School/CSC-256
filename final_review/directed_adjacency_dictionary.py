graphdict = {}
filename = 'graph'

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

# print output
print(graphdict)
