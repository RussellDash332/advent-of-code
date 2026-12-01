from collections import *
C = Counter(map(int, open(0)))
a,b,c = C.most_common(3)
print('Part 1:', a[0]*b[0]*c[0])
a,b,c = C.most_common()[-3:]
print('Part 2:', a[0]*b[0]*c[0])