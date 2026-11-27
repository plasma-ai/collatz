"""Exact finite checks for the first-passage argument; no acquisition claim.

The all-depth bounds are proved with L11810. This checks finite banks with
exact rational arithmetic, their full ternary guards, and literal controls.
"""
from fractions import Fraction as F
from math import comb, factorial
import json

def require(p, message):
    if not p:
        raise AssertionError(message)

def forward(n, length, q=3, c=1):
    values, bits = ([n], [])
    for _ in range(length):
        bits.append(n % 2)
        n = (q * n + c) // 2 if n % 2 else n // 2
        values.append(n)
    return (values, bits)

def potential(y, q, c):
    if (q, c) == (3, 1):
        return 1 / (y + 2) ** 2
    if (q, c) == (3, -1):
        return 1 / y ** 2
    if (q, c) == (5, 1):
        return 1 / (y + 1)
    raise ValueError((q, c))

def bank(r, n, ceiling, q=3, c=1, mode='literal', source_odds=None):
    """All first crossings with at most ceiling odd inverse steps.

    Optimistic all-odd completion prunes even extensions, giving a finite
    exact tree at this odd ceiling. b is defined by y=(2**L*r-b)/q**A.
    The remaining computation is modular, independent of the real cut r.
    """
    modulus = q ** ceiling
    covered = bytearray(modulus)
    stack = [(F(r), 0, 0, 0, '')]
    mass = F(0)
    nodes = 0
    leaves = []
    while stack:
        y, A, L, b, inv = stack.pop()
        nodes += 1
        if mode == 'literal':
            hit = y < n
        else:
            hit = F(2 ** L, q ** A) <= F(n, r)
        if hit:
            require(y > 0 or mode == 'slope', 'positive literal first hit')
            residue = b * pow(2 ** L, -1, q ** A) % q ** A
            mass += F(1, q ** A)
            for z in range(residue, modulus, q ** A):
                covered[z] = 1
            if r % q ** A == residue and mode == 'literal':
                require(y.denominator == 1 and 0 < y < n, 'literal root')
                vals, bits = forward(int(y), L, q, c)
                require(vals[-1] == r and ''.join(map(str, bits)) == inv[::-1], 'entire actual join word')
                leaves.append(dict(m=int(y), L=L, A=A, word=inv[::-1], residue=residue, modulus=q ** A, slope=str(F(2 ** L, q ** A))))
            continue
        rem = ceiling - A
        if mode == 'literal':
            optimistic = (2 ** rem * ((q - 2) * y + c) / q ** rem - c) / (q - 2)
            if optimistic >= n:
                continue
        elif F(2 ** (L + rem), q ** ceiling) > F(n, r):
            continue
        stack.append((2 * y, A, L + 1, 2 * b, inv + '0'))
        if A < ceiling:
            stack.append(((2 * y - c) / q, A + 1, L + 1, 2 * b + c * q ** A, inv + '1'))
    bound = potential(F(r), q, c) / potential(F(n), q, c)
    if mode == 'slope':
        bound = F(n, r) ** 2
    require(mass <= bound, 'weighted first-passage bound')
    union = F(sum(covered), modulus)
    require(union <= mass, 'union bound')
    result = dict(r=r, n=n, q=q, c=c, ceiling=ceiling, mode=mode, nodes=nodes, weighted_mass=str(mass), union_mass=str(union), upper_bound=str(bound), actual_roots=leaves[:5], actual_root_count=len(leaves))
    if source_odds is not None:
        require(source_odds <= ceiling, 'conditional precision')
        cm = q ** source_odds
        result.update(source_odds=source_odds, compulsory_residue=r % cm, conditional_union_mass=str(F(sum(covered[r % cm::cm]), modulus // cm)), generic_conditional_bound=str(cm * bound))
    return result

def checks():
    rows = []
    for q, c, minimum in [(3, 1, 4), (3, -1, 1), (5, 1, 1)]:
        for numerator in range(10 * minimum, 5001):
            y = F(numerator, 10)
            defect = potential(y, q, c) - potential(2 * y, q, c) - potential((2 * y - c) / q, q, c) / q
            require(defect >= 0, ('potential', q, c, y))
        for r in [100, 200, 400, 800]:
            rows.append(bank(r, 50, 8, q, c))
    for ceiling in [7, 10, 12]:
        for ratio in [2, 4, 8, 16]:
            rows.append(bank(100 * ratio, 100, ceiling, mode='slope'))
    for r, n in [(20, 8), (593, 27), (9232, 27), (250, 100)]:
        rows.append(bank(r, n, 10))
    mirrors = []
    for j in [3, 5, 9, 21, 41, 81]:
        n = 2 ** (j + 1) - 1
        m = (n - 1) // 2
        nv, nb = forward(n, j + 3)
        mv, mb = forward(m, j + 2)
        require(nv[-1] == mv[-1] == (3 ** (j + 1) - 1) // 4, 'native mirror')
        require(0 < m < n and min(nv[1:]) > n, 'paid join before own descent')
        require(2 ** (j + 3) > n, 'late parity clock')
        floor = min(nv[max(0, len(nv) - 21):])
        mirrors.append(dict(j=j, n=n, m=m, input_time=j + 3, output_time=j + 2, meet=nv[-1], window20_floor=str(F(floor, n))))
    conditioned = []
    for q, c, n, t, J in [(3, 1, 15, 6, 5), (3, 1, 60507, 7, 7), (3, 1, 92583, 7, 7), (3, 1, 10459, 7, 7), (3, 1, 263259, 8, 7), (3, -1, 5, 3, 6), (3, -1, 17, 11, 5), (5, 1, 5, 8, 4), (5, 1, 17, 7, 4)]:
        values, bits = forward(n, t, q, c)
        r = values[-1]
        row = bank(r, n, sum(bits) + J, q, c, source_odds=sum(bits))
        row.update(source_time=t, source_word=''.join(map(str, bits)))
        conditioned.append(row)
        if (q, c) == (3, 1):
            require(F(3) ** sum(bits) * F(n + 2, r + 2) ** 2 >= 1, 'source-conditioning upper bound is vacuous')
    require(conditioned[0]['conditional_union_mass'] == '1', 'actual source cylinder forces a paid word')
    y = 80
    vals, bits = forward(35, 2)
    require(vals[-1] == y and bits == [1, 1] and (35 < 40), 'forced ternary class gives conditional probability one')
    cycles = [(3, -1, [5, 7, 10]), (3, -1, [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]), (5, 1, [13, 33, 83, 208, 104, 52, 26]), (5, 1, [17, 43, 108, 54, 27, 68, 34])]
    for q, c, cyc in cycles:
        require(all((forward(v, 1, q, c)[0][-1] == cyc[(i + 1) % len(cyc)] for i, v in enumerate(cyc))), 'native cycle')
    products = []
    for k in range(1, 11):
        product = F(1)
        M = 10 * k
        for z in range(k + 1, M + 1):
            product *= 1 - F(k * k, z * z)
        exact = F(factorial(k) ** 2 * factorial(M - k) * factorial(M + k), factorial(2 * k) * factorial(M) ** 2)
        require(product == exact > F(1, comb(2 * k, k)), 'finite survival product')
        products.append(dict(k=k, M=M, finite_product=str(product), limit=str(F(1, comb(2 * k, k)))))
    for j in range(1, 20):
        for a in range(1, 20, 2):
            if 3 ** j * a % 4 != 1:
                continue
            n = 2 ** (j + 1) * a + 1
            m = (n + 1) // 2
            require(forward(n, j + 3, 3, -1)[0][-1] == forward(m, j + 2, 3, -1)[0][-1] == (3 ** (j + 1) * a + 1) // 4, 'minus mirror with its correct guard')
    avoided = []
    for k in [3, 5, 7, 9, 11, 21, 41]:
        n = 8 ** k - 5
        values, bits = forward(n, 3 * k + 4)
        require(bits[:3 * k] == [1, 1, 0] * k and values[3 * k] == 9 ** k - 5, 'unchanged positive source realizes long no-double-even prefix')
        require(n % 12 == 3 and 0 < n < 2 ** (3 * k), 'ordinary source and minimum congruences')
        require(min(values[1:3 * k + 1]) > n, 'literal no descent through prefix')
        available = []
        paid = []
        for t, y in enumerate(values[:3 * k]):
            if y % 2 == 0:
                continue
            d = (y + 1 & -(y + 1)).bit_length() - 1
            a = (y + 1) // 2 ** d
            if 3 ** (d - 1) * a % 4 != 3:
                continue
            m = (y - 1) // 2
            require(forward(m, d + 1)[0][-1] == forward(y, d + 2)[0][-1], 'available generalized mirror, including depth one')
            available.append([t, m])
            if m < n:
                paid.append([t, m])
        if k >= 7:
            require(not paid, 'every mirror anchored in this prefix is unpaid')
        avoided.append(dict(k=k, n=n, end=values[3 * k], time=3 * k, available_mirrors=available, paid_mirrors=paid))
    return dict(banks=rows, mirrors=mirrors, conditioned=conditioned, cycles=cycles, survival_products=products, mirror_avoidance=avoided)
