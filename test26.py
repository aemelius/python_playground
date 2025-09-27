# "An undirected graph has a cycle if and only if a depth-first search (DFS) finds an edge that points to an already-visited vertex (a back edge)"tr

def get_links(i, input):
    result=[]
    for index in range(0, len(input[i])):
        if input[i][index]==1:
            result.append(index)
    return result

def is_tree(node, input, ancestors, father):

    links=get_links(node, input)
    print('Current node: {}'.format(node))
    print('ancestors: {}'.format(ancestors))
    print('links: {}'.format(links))
    # if link is in ancestor which is not a father itself, I've got a loop
    if any(x in ancestors - set([father]) for x in links):
        return False
    # set, therefore add
    ancestors.add(node)
    for link in links:
        if link not in ancestors: # if it is, I have already visited it
            if not is_tree(link, input, ancestors, node):
                return False
    # no links point to ancestor which is not father
    return True
    
    

def main():
    input=None
    
    input=[
        [0,1,0,1],
        [1,0,1,0],
        [0,1,0,0],
        [1,0,0,0]
    ]
    
    size= len(input)
    
    # connected graph: no isolated ones
    # undirected (matrix is symmetrical)
    # tree: no loops
    # size is 4
    result=is_tree(0, input, set(), None)
    print(result)

if __name__ == "__main__":
    main()
