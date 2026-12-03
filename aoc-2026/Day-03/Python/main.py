M = [*open(0)]
H = {(r, c) for r in range(len(M)) for c in range(len(M[0])-1) if '.'>M[r][c]}
x = sum(((r-s==c-d>0)+1j)*(((r+s-d+c)/2, (c+d-r+s)/2) in H)*(((r+s+d-c)/2, (c+d+r-s)/2) in H) for r,c in H for s,d in H if (r,c)>(s,d))
print('Part 1:', int(x.real), '\nPart 2:', int(x.imag)//2)