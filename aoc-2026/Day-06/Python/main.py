# Don't care, let it be semi-golfed
G={};F=G.setdefault
[[t:=s.split('-'),[F(a:=int(t[0]),[]).append(b)!=F(b,[]).append(a)for b in map(int,t[1].split(','))]]for s in open(0)]
C=[1,2,3]+[i for i in G if len(G[i])<3]
E=lambda s:[D:={s:0},Q:=[s],[v not in D and D.update({v:D[u]+1})!=Q.append(v)for u in Q for v in G[u]]][0]
H=[*map(E,C)]
print('Part 1:',Z:=max(set.intersection(*([M:=max(h.values()),{i for i in G if h[i]==M//2}][1]for h in H[3:]))))
P=[(47,30),(29,59),(56,35)]
for i in range(3,7):
    if H[i][3]-H[i][1]==14:a=H[i][2026];c=i
    elif H[i][1]-H[i][2]==47:b=H[i][2026];d=H[c][C[i]]
for x in range(99):
    for y in range(99):
        if all(abs(p-x)+abs(q-y)==H[c][k]for (p,q),k in zip(P,(1,2,3)))*all(abs(p-x-(a+b-d)//2)+abs(q-y-(d+a-b)//2)==k[2026]for (p,q),k in zip(P,H)):
            print(f'Part 2: {x+(a+b-d)//2},{y+(a+d-b)//2}')