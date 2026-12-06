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