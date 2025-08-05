graphdict = {}
filename = 'example3'

# get input from file
with open('./dicts/' + filename + '.txt') as inpt:
    for line in inpt:
        nodes = line.strip().split()

        # edge is only between one or two nodes
        assert len(nodes) == 1 or len(nodes) == 2
        # create empty node or return node as is
        neighbors = graphdict.setdefault(nodes[0],set())
        # if there is an edge, add to node
        if len(nodes) == 2:
            neighbors.add(nodes[1])
            otherneighbors = graphdict.setdefault(nodes[1],set())
            otherneighbors.add(nodes[0])

# add output to file
with open(filename + 'Dict.txt','w') as outpt:
    print(graphdict,file = outpt)
