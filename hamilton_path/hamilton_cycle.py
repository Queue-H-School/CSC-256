graphdict = {}
filename = 'hamilton_cycle'

def hamilton_cycle(graphdict, path):
    assert len(path) > 0

    # ground case
    if (path[-1] == path[0]):
        return path

    for n in graphdict[path[-1]]:
        if n in path:
            continue
        extended_path = hamilton_cycle(graphdict, path + [n])
        if extended_path != []:
            return extended_path
    return []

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

# write to output
with open(filename + 'Dict.txt','w') as outpt:
    print(graphdict,file = outpt)

print(hamilton_cycle(graphdict, ['a', 'b']))