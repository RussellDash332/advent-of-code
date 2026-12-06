S = [s[1:-1] for s in input().split()]
D = [0]+[1e9]*9999
Q = [0]
for u in Q:
    for p in S:
        x = str(u)
        if p[0]=='b': y = x[:-1] or '0'
        elif p[0]=='o': y = oct(int(x))[2:]
        elif p[0]=='/': y = str(int(x)//int(p[1:]))
        elif p[0]=='*': y = str(int(x)*int(p[1:]))
        elif '-' in p: y = x.replace(p[0], p[3])
        else: y = str(int(x+p))
        v = int(x if len(y)>4 else y)
        if D[v]>D[u]+1: D[v] = D[u]+1; Q += [v]
print('Part 1:', sum(i for i in Q if D[i]<4))
print('Part 2:', sum(Q))