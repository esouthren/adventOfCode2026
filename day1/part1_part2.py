from collections import Counter
import math

# What do you get if you multiply together the three IDs which appear most often?

f = open('input.txt', 'r')
c = Counter([int(line) for line in f])

frequencySort = sorted(c, key=c.get)

leastCommon = frequencySort[0:3]
mostCommon = frequencySort[-3:]

print(f'Most common: {mostCommon} / {math.prod(mostCommon)}')
print(f'Least common: {leastCommon} / {math.prod(leastCommon)}')







