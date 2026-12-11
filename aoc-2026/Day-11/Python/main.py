E = [*open(0)]
def f(acc):
    for e in E: acc = eval(e[5:].strip()+' else acc'*('if' in e))
    return acc
print('Part 1:', f(2026))

merge_intervals=lambda i:[M:=[],[M.append(M and-~(a:=M[-1])[1]>=j[0]<=j[1]>=~-a[0]and[M.pop(),min(a[0],j[0]),max(a[1],j[1])][1:]or j)for j in sorted(i)]][0]

I = [(2026, 2026)]
for e in E[::-1]:
    e = e.split(); hi = 1e99; lo = -hi
    if e[-2] == '>': lo = -~int(e[8])
    elif e[-2] == '<': hi = ~-int(e[8])
    x = int(e[2*-~(e[2]=='acc')])
    J = []
    for a, b in I:
        p, q = (a-x, b-x) if e[2] == 'acc' else (x-b, x-a)
        J += [(max(p,lo),min(q,hi))] if max(p,lo)<=min(q,hi) else []
        J += [(a,min(b,lo-1))] if a<=lo-1 and e[7]=='>' else []
        J += [(max(a,hi+1),b)] if b>=hi+1 and e[7]=='<' else []
    I = merge_intervals(J)
print('Part 2:', sum(b-a+1 for a,b in I))