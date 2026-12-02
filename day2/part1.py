# red (r), orange (o), yellow (y), green (g), blue (b), and violet (v).
d = {'r':1, 'o': 2, 'y': 3, 'g': 4, 'b': 5, 'v': 6}

# any distance = (end - start) % 6 ?
# modulos of 6?

def distance(input):
    pos = 1
    dist = 0
    for i in input:
        x = (d[i] - pos) % 6
        if x == 0:
            dist += 6
        else:
            dist += x
        pos = d[i]
    print(f'total dist: {dist}')
    return dist

assert distance('roygbv') == 11
assert distance('vbgyor') == 30
assert distance ('vvvvvv') == 35

f = open('input.txt', 'r')
chars = [l for l in f][0].rstrip()
distance(chars)

