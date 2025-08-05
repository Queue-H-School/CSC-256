# the masterlist
graphdict = {}

# can use any wordlength, but things start to peter out around 13
wordlength = 4
filename = 'google-10000-english-usa.txt'

# open and read file
with open(filename) as inpt:
    for line in inpt:
        node = line.strip().split()

        # only use words of the same designated length
        if len(node[0]) == wordlength:
            # create empty node or return node as is
            neighbors = graphdict.setdefault(node[0], set())

            # if there is an edge, add to node
            for x in graphdict:
                # check if the words have one and only one letter in difference
                if sum(1 for a, b in zip(node[0], x) if a != b) == 1:
                    # add other word to current list of neighbors
                    neighbors.add(x)
                    # add current word to other word's list of neighbors
                    otherneighbors = graphdict.setdefault(x, set())
                    otherneighbors.add(node[0])


# add output to file
with open('./word-length/word-length-' + str(wordlength) + '.txt','w') as outpt:
    for x in graphdict:
        # formatting output so its readable
        out = graphdict.setdefault(x)
        print(f"'{x}': {out}", file = outpt)
