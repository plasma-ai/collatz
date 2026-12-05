from fractions import Fraction as Q
from itertools import accumulate, combinations
from math import gcd
from subprocess import run


def row(w, i):
    k = len(w)
    h = [0] * k
    power = 1
    for s in range(k):
        j = (i + s) % k
        h[j] = 3**(k-1-s) * power
        power <<= w[j]
    return h


def data(w):
    k = len(w)
    d = 2**sum(w) - 3**k
    r = [sum(row(w, 0))]
    for e in w:
        z, rem = divmod(3*r[-1] + d, 2**e)
        assert rem == 0
        r.append(z)
    assert r.pop() == r[0]
    return d, r


def residues(w, d):
    return [pow(2, s, d)*pow(3, -i, d) % d
            for i, s in enumerate(accumulate(w, initial=0)) if i < len(w)]


def positions(w, r, d):
    k = len(w)
    return [i for i in range(k) if k >= 3 and w[i] == 1
            and w[(i+1) % k] == 2 and r[i] < 3*d]


def necklaces(k):
    for b in range(k+1):
        if 2**(k+b) <= 3**k:
            continue
        for places in combinations(range(k), b):
            w = [1]*k
            for i in places:
                w[i] = 2
            if all(w <= w[i:] + w[:i] for i in range(1, k)):
                yield tuple(w)


def scan(words):
    lines, expected = [], []
    total = hits = 0
    for w in words:
        k = len(w)
        d, r = data(w)
        v = residues(w, d)
        coef = {}
        for i in positions(w, r, d):
            j = (i+2) % k
            h = [b-a for a, b in zip(row(w, i), row(w, j))]
            assert min(h) > 0 and 8*sum(h) == r[i]+5*d < 8*d
            assert h == [h[0]*x % d for x in v]
            assert sum(x for e, x in zip(w, h) if e == 1)*2 == sum(h)
            for z in range(k):
                assert (h[z-1] << w[z-1])-3*h[z] == d*((z == j)-(z == i))
            assert 3*h[i] > d and 4*h[(j-1) % k] > d
            assert h[0] not in coef
            coef[h[0]] = i
        lines.append(" ".join(map(str, [k, d, *v])))
        expected.append(set(coef))
        total += d-1
        hits += len(coef)
    out = run(["./tmp/classes"], input="\n".join(lines)+"\n", text=True,
              capture_output=True, check=True).stdout.splitlines()
    assert len(out) == len(words)
    for line, want in zip(out, expected):
        assert list(map(int, line.split())) == sorted(want)
    print("class scan", len(words), total, hits)


def factor_tests(w):
    k = len(w)
    d, r = data(w)
    g = gcd(d, r[0])
    assert g == gcd(*r) and all(gcd(z, d) == g and z % 2 for z in r)
    matrix = [[0]*k for _ in w]
    for i, e in enumerate(w):
        matrix[i][i] = -3
        matrix[i][(i+1) % k] += 2**e
    det = 1
    for j in range(k):
        det *= matrix[j][j]
        for i in range(j+1, k):
            if matrix[i][j]:
                scale = Q(matrix[i][j], matrix[j][j])
                matrix[i] = [a-scale*b for a, b in zip(matrix[i], matrix[j])]
    assert det == (-1)**(k+1)*d
    matrix = [row(w, i) for i in range(k)]
    assert list(map(sum, matrix)) == r
    ratios = []
    groups = [{} for _ in range(k)]
    for i in range(k):
        z = i
        power = three = 1
        offset = 0
        gain = Q(1)
        word = ()
        local = []
        for s in range(k+1):
            ratio = Q(power, three)
            assert ratio == Q(r[i], r[z])*gain
            assert power*r[z] == three*r[i] + offset*d
            assert Q(offset, power) <= Q(3, 2)**s - 1
            if s == k:
                assert ratio == Q(2**sum(w), 3**k)
                break
            local.append(ratio)
            groups[s].setdefault(word, []).append((i, r[z]))
            word += (w[z],)
            gain *= Q(3*r[z]+d, 3*r[z])
            offset = 3*offset + power
            power <<= w[z]
            three *= 3
            z = (z+1) % k
        assert sum(local)*3**(k-1) == r[i]
        ratios.extend(local)
        nxt = matrix[(i+1) % k]
        assert all((b << w[i])-3*a == d*(i == j)
                   for j, (a, b) in enumerate(zip(matrix[i], nxt)))
        if k >= 3 and (w[i], w[(i+1) % k]) == (1, 2):
            end = matrix[(i+2) % k]
            for j in range(k):
                ratio = Q(9, 8)
                if (j-i) % k < 2:
                    ratio *= Q(2**sum(w), 3**k)
                assert end[j] == ratio*matrix[i][j]
    assert max(r)-min(r) <= k*3**(k-1)*(max(ratios)-min(ratios))
    assert min(r) >= 3**k-2**k
    if k >= 2:
        assert min(r) > 3**(k-1)
    full = Q(2**sum(w), 3**k)
    assert min(ratios+[full]) >= Q(min(r), max(r))
    assert max(ratios+[full]) <= Q(max(r), min(r))*full
    binary = "".join("1" + "0"*(e-1) for e in w)
    numerators = []
    value = r[0]
    for bit in map(int, binary):
        assert value % 2 == bit
        numerators.append(value)
        value = (3**bit*value + bit*d)//2
    assert value == r[0]
    rotations = [binary[i:]+binary[:i] for i in range(len(binary))]
    for i, j in combinations(range(len(binary)), 2):
        x = abs(numerators[i]-numerators[j])
        if x:
            h = (x & -x).bit_length()-1
            assert rotations[i][:h] == rotations[j][:h]
            assert rotations[i][h] != rotations[j][h]
        else:
            assert rotations[i] == rotations[j]
    primitive = all(w != w[i:]+w[:i] for i in range(1, k))
    assert (len(set(r)) == k) == primitive
    if not primitive:
        return 0
    pairs = 0
    spread = max(r)-min(r)
    for s, classes in enumerate(groups):
        bound = 2*3**s
        for word, ends in classes.items():
            for (i, a), (j, b) in combinations(ends, 2):
                x = abs(a-b)
                assert x and (x << sum(word)) == 3**s*abs(r[i]-r[j])
                assert x % (g*bound) == 0
                stripped = x
                for p in (2, 3):
                    while stripped % p == 0:
                        stripped //= p
                assert stripped % g == 0 and stripped*bound <= x
                if x < bound*d:
                    assert g < d
                pairs += 1
        ends = sorted(a for _, a in max(classes.values(), key=len))
        if len(ends) > 1:
            gap = min(b-a for a, b in zip(ends, ends[1:]))
            assert gap*(len(ends)-1) <= spread
            p = len(classes)
            if spread < bound*d*((k+p-1)//p-1):
                assert gap < bound*d and g < d
    return pairs


small = []
count = holders = 0
largest = (Q(0), 0)
for k in range(1, 21):
    for w in necklaces(k):
        d, r = data(w)
        assert min(r) >= d
        count += 1
        if positions(w, r, d):
            holders += 1
            largest = max(largest, (Q(min(r), d), k))
        if k <= 14:
            small.append(w)
print("criterion census", count, holders, largest)
scan(small)
long = ["12"+"1"*4+"2"*9, "1222"*4, "1"*7+"2"*10,
        "1"*7+"2"*11, "1"*7+"2"*12, "1"*8+"2"*12, "1"*9+"2"*13]
for s in long:
    scan([tuple(map(int, s))])
control = (1, 1, 1, 3, 1, 3)
d, r = data(control)
v = residues(control, d)
print("control", d, gcd(*r), min((Q(sum(t*x % d for x in v), d), t)
                                  for t in range(1, d)))
wide = tuple(1 + (7*i+3)%4 for i in range(126)) + (4,)
for w, d, r in [((1, 2, 2), 5, [23, 37, 29]),
                ((1, 1, 2, 3), 47, [73, 133, 223, 179]),
                ((1, 1, 1, 2, 3), 13, [227, 347, 527, 797, 601])]:
    assert data(w) == (d, r)
    factor_tests(w)
assert [b-a for a, b in zip(row((1, 2, 2, 2), 0),
                            row((1, 2, 2, 2), 2))] == [21, 14, 3, 4]
print("matching pairs with multiplicity", sum(map(factor_tests, small +
      [tuple(map(int, s)) for s in long] + [control, wide])))
