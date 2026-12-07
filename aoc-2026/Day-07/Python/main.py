from z3 import *
Q = [x.strip().split() for x in open(0)]
S = Solver(); T = Solver()
M = {}; N = {}
def add(v):
    if v not in M: M[v] = Real(v+'x'); N[v] = Real(v+'y')
for c in Q:
    add(c[0])
    if len(c) < 5:
        x, y = map(int, c[3].split(','))
        S.add(M[c[0]] == x); T.add(N[c[0]] == y)
    elif len(c) < 6:
        add(c[4])
        x, y = map(int, c[2].split(','))
        S.add(M[c[0]] == M[c[4]]+x); T.add(N[c[0]] == N[c[4]]+y)
    else:
        add(c[3]); add(c[5])
        S.add(2*M[c[0]] == M[c[3]]+M[c[5]])
        T.add(2*N[c[0]] == N[c[3]]+N[c[5]])
assert S.check() == sat and T.check() == sat
s = S.model(); t = T.model()
print(f"Part 1: {s[M['SHOVEL']]},{t[N['SHOVEL']]}")
print(f"Part 2: {s[M['X']]},{t[N['X']]}")