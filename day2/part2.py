from collections import Counter

# red (r), orange (o), yellow (y), green (g), blue (b), and violet (v).
r = ['x', 'r', 'o', 'y', 'g', 'b', 'v']

# we could: create a Counter of all elements in the string; then iterate and subtract from the Counter until the counter is empty.

def shuffle(input):
    pos = 1
    c = Counter(input)
    dist = 0
    while sum(c.values()) > 0:
        for i in range(6, 0, -1):
            bestOptionPos = (i + pos) % 6
            if bestOptionPos == 0:
                bestOptionPos = 6
            bestOptionChar = r[bestOptionPos]

            if c[bestOptionChar] > 0:
                dist += i
                c[bestOptionChar] -= 1
                pos = bestOptionPos
                break

    print(f'total dist: {dist}')
    return dist

assert shuffle('rybryb') == 32
assert shuffle('vrvbvg') == 33
assert shuffle('groovyyoyo') == 55
assert shuffle ('roygbvroygbvroygbv') == 103

f = open('input.txt', 'r')
chars = [l for l in f][0].rstrip()
shuffle(chars)