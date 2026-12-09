R = len(M:=[[*x.strip()] for x in open(0)]); C = len(M[0])
H = dict(zip('|-F7LJ', (2, 3, 5, 7, 11, 13)))
if M[0][0] != '#': M[0][0] = 'F'
if M[0][-1] != '#': M[0][-1] = '7'
if M[-1][0] != '#': M[-1][0] = 'L'
if M[-1][-1] != '#': M[-1][-1] = 'J'

for _ in '.'*R*C:
    z = 0
    for r in range(R):
        for c in range(C):
            if M[r][c]!='.': continue
            for t in ['', '.']:
                b = 0
                for i, (dr, dc, w) in enumerate(((-1, 0, '|F7'), (1, 0, '|LJ'), (0, -1, '-FL'), (0, 1, '-7J'))):
                    if R>r+dr>-1<c+dc<C and M[r+dr][c+dc] in w+t: b |= 1<<i
                if b.bit_count() == 2:
                    M[r][c] = '...|.J7..LF.-'[b]; z = 1; break
    if z<1: break
Z = 0
for r in range(R):
    for c in range(C):
        if M[r][c] in H: Z += H[M[r][c]]*(r+1000*c+1)
print('Part 1:', Z)

import sys; sys.setrecursionlimit(R*C*2)
class UFDSRB:
    def __init__(s, n): s.p = [-1]*n; s.o = []; s.n = n
    def find(s, u):
        while s.p[u] > -1: u = s.p[u]
        return u
    def union(s, u, v):
        if (u:=s.find(u)) != (v:=s.find(v)):
            if s.p[u] > s.p[v]: u, v = v, u
            s.o.append((v, s.p[v])); s.n -= 1; s.p[u] += s.p[v]; s.p[v] = u
            return 1
        return 0
    def undo(s):
        if s.o: v, x = s.o.pop(); s.p[s.p[v]] -= x; s.p[v] = x; s.n += 1
Z = 0; U = UFDSRB(R*C)
for r in range(R):
    for c in range(C):
        for dr, dc, w, x in ((-1, 0, '|F7', '|LJ'), (1, 0, '|LJ', '|F7'), (0, -1, '-FL', '-7J'), (0, 1, '-7J', '-FL')):
            if R>r+dr>-1<c+dc<C and M[r+dr][c+dc] in w and M[r][c] in x: U.union(r*C+c, r*C+c+dr*C+dc)
T = sum(x.count('#') for x in M)
def bt(p):
    if p == R*C: return U.n == T+1
    r, c = p//C, p%C
    if M[r][c] != '.': return bt(p+1)
    b = e = 0
    for i, (dr, dc, w) in enumerate(((-1, 0, '|F7'), (1, 0, '|LJ'), (0, -1, '-FL'), (0, 1, '-7J'))):
        if R>r+dr>-1<c+dc<C:
            if M[r+dr][c+dc] in w: b |= 1<<i
            if M[r+dr][c+dc] in w+'.': e |= 1<<i
    for d in (3, 5, 6, 9, 10, 12):
        if d&e == d and d&b == b:
            z = w = 0
            for i, (dr, dc) in enumerate(((-1, 0), (1, 0), (0, -1), (0, 1))):
                if d>>i&1==(b>>i&1 or not e>>i&1)>0:
                    q = U.union(r*C+c, r*C+c+dr*C+dc); z += q
                    if q<1 and U.n != T+1: w = 1
            if w:
                while z: U.undo(); z -= 1
                continue
            M[r][c] = '...|.J7..LF.-'[d]
            if bt(p+1): return 1
            while z: U.undo(); z -= 1
            M[r][c] = '.'
    return 0
bt(0)
for r in range(R):
    for c in range(C):
        if M[r][c] in H: Z += H[M[r][c]]*(r+1000*c+1)
print('Part 2:', Z)