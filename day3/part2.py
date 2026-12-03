# iterate over the input and find the coordinates of all trees
# iterate the list: for each tree, make a line to another and check the potential square
# store the coordinates of all found squares to avoid checking duplicates

def trees(input):
    t = []
    l = len(input)
    for r in range(l):
        for c in range(l):
            if input[r][c] == '#':
                t.append((r,c))
    return t

def squares(input):
    treesList = trees(input) 
    treeSet = set(treesList) 
    foundSquares = set()
    l = len(input)
    for i in range(len(treesList)-1):
        currTree = treesList[i]
        for n in range(i+1, len(treesList)):
            rDiff = treesList[n][0] - currTree[0]
            cDiff = treesList[n][1] - currTree[1]
            # can we find a valid square for this 'line' ?
           
            nextTree = treesList[n]
            a = (currTree[0] + cDiff, currTree[1] - rDiff)
            b = (nextTree[0] + cDiff, nextTree[1] - rDiff)

            if (0 <= a[0] < l and 0 <= a[1] < l and 
                0 <= b[0] < l and 0 <= b[1] < l and
                a in treeSet and b in treeSet):

                foundSquares.add(frozenset((currTree, nextTree, a, b)))

    print(f'total number of trees: {len(foundSquares)}')
    return len(foundSquares)
    
test = ['#.###',
'.##.#',
'##.##',
'.#.#.',
'.##.#']


# '#.###',
# '.##.#',
# '##.##',
# '.#.#.',
# '.##.#'

assert squares(test) == 5
f = open('input.txt', 'r')
input = [line for line in f]

squares(input)



