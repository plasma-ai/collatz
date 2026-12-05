from fractions import Fraction as Q
from math import gcd


def direct(n):
    allowed = [set() for _ in range(n+1)]
    for s in range(1, n+1):
        z = 3**(20*s)
        allowed[s] = {h for h in range(s, 2*s+1)
                      if z <= 2**(20*h+21) and 2**(20*h) <= z*2**21}
    counts = [0]*(n+1)

    def visit(prefix):
        t = len(prefix)-1
        counts[t] += 1
        if t < n:
            for e in (1, 2):
                h = prefix[-1]+e
                if all(h-prefix[-s] in allowed[s] for s in range(1, t+2)):
                    visit(prefix + [h])

    visit([0])
    return counts


def anchored(n):
    levels = {0: [0]}
    for d in range(-n, n+1):
        if d:
            b = (3**abs(d)).bit_length()
            base = b-1 if d > 0 else -b
            z = Q(3)**(20*d)
            levels[d] = [h for h in range(base, base+3)
                         if z <= Q(2)**(20*h) <= z*2**21]
    total = 0
    for j in range(n+1):
        counts = dict.fromkeys(levels[-j], 1)
        for d in range(1-j, n-j+1):
            counts = {h: counts.get(h-1, 0)+counts.get(h-2, 0)
                      for h in levels[d]}
        total += sum(counts.values())
    return total


def log_bounds(k, terms=245):
    z = Q(k-1, k+1)
    low = sum(2*z**(2*i+1)/(2*i+1) for i in range(terms))
    tail = 2*z**(2*terms+1)/((2*terms+1)*(1-z*z))
    return low, low+tail


counts = direct(121)
assert all(counts[a+b] <= counts[a]*counts[b]
           for a in range(122) for b in range(122-a))
for n in (0, 10, 20, 40, 120, 121, 240):
    f = anchored(n)
    if n < len(counts):
        assert f == counts[n]
    print("F", n, f)
assert anchored(240) <= counts[120]**2

l2, h2 = log_bounds(2)
l3, h3 = log_bounds(3)
assert 2**79 < 3**50 and 3**5 < 2**8
assert 3**2050 > 2**3249 and 3**205 < 2**327
assert Q(3249, 2050)-Q(79, 50) == Q(8, 5)-Q(327, 205) == Q(1, 205)
assert 359**10 < Q(8, 5)**133*l2**10 < Q(8, 5)**133*h2**10 < 360**10
s20 = sum(Q(1, k*2**k) for k in range(1, 21))
a, b = Q(20706, 10000), Q(4829, 10000)
assert a**20 > 2**21 and b**20*2**21 < 1 and s20 < l2
cup = 120*(a-b)/s20
assert cup < 275 and 120/l2 < Q(17313, 100)
x = Q(2070529847, 10**9)
y = x+Q(1, 10**9)
assert x**20 < 2**21 < y**20 and y < Q(209, 100)
print("millionths, floors", int(10**6*120*(x-1/x)/h2),
      int(10**6*120*(y-1/y)/l2), int(10**6*cup+Q(1, 2)))
k0 = 2*5280**14
print("K0", k0)
for m in (13, 14, 15, 30):
    lhs = 3**(1200*m)
    rhs = 275**10*5280**(10*m)*(2*5280**(m+1))**133
    assert (lhs > rhs) == (m >= 14)
    assert 120*m < 2*5280**m
    print("bit lengths", m, lhs.bit_length(), rhs.bit_length())
assert 3**1200 > 5280**143 and 2**36 < k0
print("growth bits", (3**1200).bit_length(), (5280**143).bit_length())

p = 150698572731878288232467542102014409941124403868859178
q = 95080213357294323768489401787790727620245610958820049
assert q >= k0
for a, b in ((p, q), (485, 306)):
    assert gcd(a, b) == 1 and 120 < b < a < 2*b
    assert 0 < a-b*h3/l2 < a-b*l3/h2 < Q(1, b)
p, q = 485, 306
marks = {q-6, q-4, q-2}
prefix = [p*i//q + (p*i % q in marks) for i in range(2*q+1)]
arcs = []
for i in range(q):
    offsets = []
    for s in range(q):
        h = prefix[i+s]-prefix[i]
        assert 3**(20*s) <= 2**(20*h+21) and 2**(20*h) <= 2**21*3**(20*s)
        offsets.append(h-p*s//q)
    top = max(offsets)
    width = top-min(offsets)
    assert width in (1, 2)
    if width == 1:
        high = {p*s % q for s in range(q) if offsets[s] == top}
        arcs.append(sum((v-1) % q not in high for v in high))
assert all(a >= 3 for a in arcs)
print("cuts, 3 / 4 / other", arcs.count(3), arcs.count(4), q-len(arcs))
s = pow(p, -1, q)
i, j = ((r*s) % q for r in (q-7, q-6))
assert (prefix[i+s]-prefix[i])-(prefix[j+s]-prefix[j]) == 2
