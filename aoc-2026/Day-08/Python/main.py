from math import*
S, s, t = open(0); L = len(S)-7
f = lambda x: x>L and f((n:=ceil((.25+2*(x-L))**.5-.5))*(n+3)//2+L-x) or S[x+5]
s = int(s[16:]); t = int(t[17:])
print('Part 1:', ''.join(map(f, range(s, s+t))))
s += 10**14
print('Part 2:', ''.join(map(f, range(s, s+t))))