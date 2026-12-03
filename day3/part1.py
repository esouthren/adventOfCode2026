def squares(input):
    # for each tree, ask 'are you the top left corner of a square?'
    # iterate each row and column except the last of each
    # when we find a tree, check for any horizontal rows starting from t
    l = len(input)
    count = 0
    for r in range(l):
        for c in range(l):
            # [r][c] is the current element in the input
            #  let's check if it's a tree!
            val = input[r][c]
            if val == '#':
                print(f'found a tree at {r}/{c}')
                count += isTopLeftCorner(input, r, c)
    print(f'total number of trees: {count}')
    return count

def isTopLeftCorner(input, r, c):
    # start looking for other trees in the same row, 
    #  then check if there's a corresponding (same size) bottom row
    l = len(input)
    count = 0
    for i in range(c+1, l):
        val = input[r][i]
        if val == '#':
            # we've found a potential square
            # we need to know the length of the side
            # and then check the corresponding 'bottom' for validity
            squareLen = i - c
            if r + squareLen < l:
                bottomLeftVal = input[r+squareLen][c]
                bottomRightVal = input[r+squareLen][i]
                if bottomLeftVal == '#' and bottomRightVal == '#':
                    print(f'found a square!! starting at {r}/{c}')
                    count += 1  
    return count
    
test = ['#.#.#',
'.....',
'#.#.#',
'.#...',
'#.#.#']

assert squares(test) == 5


f = open('input.txt', 'r')
input = [line for line in f]

squares(input)



#   #.#.#
#   .....
#   #.#.#
#   .....
#   #.#.#