# Semi-golfed again
E=enumerate;D=(-1,0,1,0);Z=O=1
for A in open(0).read().split('\n\n'):
 Q=[];R=[];G={}
 for r,s in E(M:=A.split()):
  for c,t in E(s):
   if t>'@':Q.append(r+c*1j)
   elif t>'.':R.append(r+c*1j)
   if t>'#':
    for i in(0,1,2,3):'#'<M[r+D[i]][c+D[i-1]]!=G.setdefault(r+c*1j,[]).append(r+D[i]+(c+D[i-1])*1j)
 S={s:0for s in Q};F=[z:=tuple(R)];T={z:0};f=tuple(Q);N={v:tuple([v,w:=v+d][w in G]for d in(-1,-1j,1,1j)) for v in G}
 for u in Q:
  for v in G.get(u,[]):
   if-~S[u]<S.get(v,1e9):S[v]=S[u]+1;Q.append(v)
 from heapq import*
 F=[(max(map(S.get,z)),0,k:=0,z)]
 while F:
  h,g,_,u=heappop(F)
  if g!=T[u]:continue
  if u==f:break
  for i in range(4):
   x=tuple(N[v][i]for v in u)
   if g+1<T.get(x,1e9):
    T[x]=g+1;k+=1
    heappush(F,(g+1+max(map(S.get,x)),g+1,k,x))
 Z*=sum(map(S.get,R));O*=T[f]
 #print(sum(map(S.get,R)),T[f])
print('Part 1:',Z)
print('Part 2:',O)