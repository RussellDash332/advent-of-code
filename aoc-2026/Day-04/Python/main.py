def f(s):
    for i in range(1, len(s)+1):
        if all(len({*s[j::i]}-{'?'})<2 for j in range(i)): return i
print('Part 1:', sum(map(f, M:=open(0).read().split())))
print('Part 2:', f(''.join(M)))