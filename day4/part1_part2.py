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

# Part 1

# f = open('input.txt', 'r')
# input = [line for line in f]
# sum = 0
# for i in input:
#     sum += instructions(i.rstrip())

# Part 2

f = open('input.txt', 'r')
input = ''.join([line.rstrip() for line in f])

COLORS = ['r', 'o', 'y', 'g', 'b', 'v']

def instructions2(input_str):
    n = len(input_str)
    
    # Try lengths from 1 upwards
    for length in range(1, n + 1):
        print(length)
        if can_form_valid_sequence(input_str, length):
            return length

def can_form_valid_sequence(input_str, length):
    n = len(input_str)
    # Build a template pattern of size `length` initialized to '?'
    pattern = ['?'] * length
    
    # 1. Map every character in the input to its position in the repeating pattern
    for i, char in enumerate(input_str):
        p_idx = i % length
        if char != '?':
            if pattern[p_idx] != '?' and pattern[p_idx] != char:
                return False  # Conflict: Two different colors claimed the same spot!
            pattern[p_idx] = char
            
    # 2. Verify that the constructed pattern matches the entire input string
    for i, char in enumerate(input_str):
        if char != '?' and char != pattern[i % length]:
            return False
            
    return True

def get_allowed_colors_at_pos(input_str, pos, length):
    valid_colors = set(COLORS)
    
    # Check every occurrence of this position in the repeating input string
    i = pos
    while i < len(input_str):
        char = input_str[i]
        if char != '?':
            # If the input has a fixed color here, ONLY that color is allowed!
            return {char}
        i += length
        
    return COLORS


assert instructions2('rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r') == 16
sum = instructions2(input)

print(f'total sum: {sum}')
