S = [*map('rvbgyo'.index,input())]
for t in (1, 2):
    p = 0
    for x in S: p = p+6-(p+x)%6
    print(f'Part {t}:',p)
    S.sort()