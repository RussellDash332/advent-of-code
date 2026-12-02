# Day 01: 142
from collections import*;C=Counter(map(int,open(0)));a,b,c,*_,d,e,f=C.most_common();print('Part 1:',a[0]*b[0]*c[0],'\nPart 2:',d[0]*e[0]*f[0])
# Day 02: 112
S=[*map('rvbgyo'.index,input())];[[p:=0,[p:=p+6-(p+x)%6for x in S],print(f'Part {t}:',p),S.sort()]for t in(1,2)]