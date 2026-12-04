# for each line: starting at char 1, see if an instruction of length 1 will work
# and continue

# o??v???y
# DFS? shortest path through all sequences. for '?' we need to iterate through all options (a)

# 'instructions' means number of letters used in the (possibly repeating) sequence)
#  this might contain duplicates!

# red (r), orange (o), yellow (y), green (g), blue (b), and violet (v).
import math
from collections import deque


def instructions(input):
    # Handle ??? and b?? cases
    x = set(input)
    if len(x) == 1:
        return 1
    if len(x) == 2:
        if '?' in x:
            return 1

    sequences = set()  
    s = deque()
    s.extend(addNext('', input))

    while s: 
        node = s.popleft()  
        if node not in sequences:
            sequences.add(node) 
            if verifyNode(input, node):
                print(f'found valid sequence {node}, returning')
                return len(node)
            else:
                # add to stack the current sequence plus the next letter? sort out wildcards?
                s.extend(addNext(node, input))
            
# Can this sequence be used to successfully build the input    
def verifyNode(input, node):
    # work out how many times we'd need to multiply the node to fit 
    # the input; do that, then check equality
    x = math.ceil(len(input) / len(node))
    sequence = node * x
    for i in range(len(input)):
        if input[i] != sequence[i] and input[i] != '?':
            return False
    return True
    

def addNext(curr, input):
    output = []
    if len(curr) == len(input):
        return []
    pos = len(curr)
    if input[pos] == '?':
        for c in ['r', 'o', 'y', 'g', 'b', 'v']:
            output.append(curr + c)
    else:
        output.append(curr + input[pos])
    return output


assert instructions('o??v???y') == 5
assert instructions('??bg?v??') == 4
assert instructions('??b?????') == 1


f = open('input.txt', 'r')
input = [line for line in f]
sum = 0
for i in input:
    sum += instructions(i.rstrip())

print(f'total sum: {sum}')
