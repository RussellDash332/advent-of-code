# Day 01: 142
from collections import*;C=Counter(map(int,open(0)));a,b,c,*_,d,e,f=C.most_common();print('Part 1:',a[0]*b[0]*c[0],'\nPart 2:',d[0]*e[0]*f[0])
# Day 02: 112
S=[*map('rvbgyo'.index,input())];[[p:=0,[p:=p+6-(p+x)%6for x in S],print(f'Part {t}:',p),S.sort()]for t in(1,2)]
# Day 03: 250
M=[*open(0)];H={(r,c)for r in range(len(M))for c in range(len(M[0])-1)if'.'>M[r][c]};[print(f'Part {t}:',sum((0,r-s==c-d>0,1)[t]*(((r+s-d+c)/2,(c+d-r+s)/2)in H)*(((r+s+d-c)/2,(c+d+r-s)/2)in H)for r,c in H for s,d in H if(r,c)>(s,d))//t)for t in(1,2)]
# Day 04: 173
f=lambda s:min(i for i in range(1,len(s)+1)if all(len({*s[j::i]}-{'?'})<2for j in range(i)));print('Part 1:',sum(map(f,M:=open(0).read().split())),'\nPart 2:',f(''.join(M)))
# Day 05: 340
S=input()[1:-1].split('] [');Q=[0];D=Q+[M:=9999]*M;[(y:=int(str(x)+p if p.isdigit()else str(x).replace(p[0],p[3])if'-'in p else[k:=ord(p[0])%6%4,z:=int(p[1:]if k<2else 1),*[x*z,x//z,x//10,oct(x)[2:]]][k+2]))<=M==D[y]!=D.__setitem__(y,D[x]+1)!=Q.append(y)for x in Q for p in S];print('Part 1:',sum(i for i in Q if D[i]<4),'\nPart 2:',sum(Q))
# Day 06: 735
Y=2026;R=[0,1,2,3];G={};F=G.setdefault;[[t:=s.split('-'),[F(a:=int(t[0]),[]).append(b)!=F(b,[]).append(a)for b in map(int,t[1].split(','))]]for s in open(0)];C=[i for i in G if len(G[i])<3]+R[1:];E=lambda s:[D:={s:0},Q:=[s],[v in D or[D:={**D,v:D[u]+1},Q.append(v)]for u in Q for v in G[u]],D][3];H=[*map(E,C)];print('Part 1:',Z:=max(set.intersection(*([M:=max(h.values()),{i for i in G if 2*h[i]==M}][1]for h in H[:4]))));a=H[c:=min(i for i in R if H[i][3]-H[i][1]>13)][Y];e=min(H[i][Y]-H[c][C[i]]for i in R if H[i][1]-H[i][2]>46);W=99+M;[print(f'Part 2: {x},{y}')for x in range(W)for y in range(W)if all((abs(p-x+(a+e)//2)+abs(q-y+(a-e)//2),abs(x-p)+abs(y-q))==(H[c][k+1],h[Y])for(p,q),k,h in zip(((47,30),(29,59),(56,35)),R,H[4:]))]
# Day 07: 535
E=1e-8;B={};Z='~';C=lambda c:complex(*map(int,c.split(',')));f=lambda r,p,a,s:[k!=p!=r.update({k:r.get(k,0)-a*v})!=abs(r[k])<E!=r.pop(k)for k,v in s.items()];[[l:=len(c:=u.split()),r:={c[0]:1,Z:C(c[3])}if l<5else{c[0]:1,c[4]:-1,Z:C(c[2])}if l<6else{c[0]:-2,c[3]:1,c[5]:1},[f(r,p,r.pop(p),B[p])for p in B if p in r],[s:={k:v/r[p:=min(r)]for k,v in r.items()},[f(t,p,t.pop(p),s)for t in B.values()if p in t],B.update({p:s})]]for u in open(0)];[[z:=B[k][Z],print(f'Part {t}: {int(z.real)},{int(z.imag)}')]for k,t in(('SHOVEL',1),('X',2))]
# Day 08: 191
S,s,t=open(0);L=len(S)-7;[print(f'Part {p+1}:',''.join(map(f:=lambda x:x>L and f((n:=round((2*x-2*L)**.5))*(n+3)//2+L-x)or S[x+5],range(u:=int(s[16:])+10**14*p,u+int(t[17:])))))for p in(0,1)]
# Day 09: 636
K=dict(zip(p:='|-F7LJ.',(2,3,5,7,11,13,0)));D=dict(zip(p,({-1,1},{-1j,1j},{1,1j},{1,-1j},{-1,1j},{-1,-1j},{1,1j,-1,-1j})));E=enumerate;Q=[{r+c*1j:{r+d+c*1jfor d in D[s]}for r,x in E(open(0))for c,s in E(x)if s>'#'}];[[[H:={**G},[[[z:={q for q in H[p]if p in H.get(q,[])},H.update({p:C if len(C:={q for q in z if len(H[q])==2})==2else z})],t>1==len(C)!=[[f:=[min(C)],v:=p,w:=2,[[w:=w+1,f.append(min(H[u]-{v})),v:=u]for u in f if len(H[u])==2]],w<len(H)!=H[p].discard(f[-1])]]for p in G],G!=H!=Q.append(H)]for G in Q]!=print(f'Part {t}:',sum(int(K[x]*(1+p.real+1e3*p.imag))for x in D for p in H if{q-p for q in H[p]}==D[x]))for t in(1,2)]