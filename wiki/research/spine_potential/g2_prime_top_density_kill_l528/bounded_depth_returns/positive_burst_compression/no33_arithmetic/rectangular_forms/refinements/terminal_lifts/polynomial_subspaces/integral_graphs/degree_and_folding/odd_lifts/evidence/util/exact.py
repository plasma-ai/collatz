"""Exact original-matrix checks; no discovery program is imported."""

import flint

flint.ctx.threads = 1
P = flint.fmpz_poly
Y = P([0, 1])


def require(condition, message):
    if not condition:
        raise ValueError(message)


def setup(n, name, word=None):
    if word is None:
        if name == "tm":
            word = [j.bit_count() % 2 for j in range(20*n+10)]
        elif name == "p1010010101":
            word = [int("1010010101"[j % 10]) for j in range(20*n+10)]
        else:
            raise ValueError(name)
    require(all(word[2*j]+word[2*j+1] == 1 for j in range(len(word)//2)),
            "balanced pairs")
    C = [0]
    for bit in word:
        C.append(C[-1]+bit)
    M = 18*n

    def u(h):
        require(0 <= M+h < len(C), "exponent inside the fixed word")
        return h*(h-1)//2+C[M+h]-C[M]

    c0 = n//2+1
    c = c0+int(word[M-c0:M+2-c0] == [1, 0])
    cols = list(range(c, 2*n+1))
    A = [[Y**u(i-k) for k in cols] for i in range(1, n+1)]
    piv = [j for j, k in enumerate(cols) if k % 2 == 0][:n//2]
    free = [j for j in range(len(cols)) if j not in piv]
    return c, cols, A, piv, free, u


def relation(A, R):
    return all(not sum((a*r for a, r in zip(row, R)), P()) for row in A)


def v2(x):
    require(bool(x), "valuation of a nonzero integer")
    return (abs(x) & -abs(x)).bit_length()-1


def scaled_value(p, L, denominator=9):
    """Return denominator**L * p(8/denominator), without normalization."""
    require(L >= p.degree(), "entire specialization denominator")
    value, power = 0, 1
    for a in reversed(list(p)):
        value = 8*value+int(a)*power
        power *= denominator
    return value*denominator**(L-p.degree()) if p else 0


def input_check(data, need_odd=True):
    n, name = data["n"], data["name"]
    c, cols, A, _, _, u = setup(n, name)
    R = [P(p) for p in data["R"]]
    require(len(R) == len(cols), "complete coordinate count")
    require(relation(A, R), "every original polynomial row")
    L = max(int(p.degree()) for p in R)
    Hf = max(abs(int(a)) for p in R[n:] for a in p)
    cap = 9**(n*n+1)*2**(16*n*n)
    price = 576*72**L*Hf
    r = [scaled_value(p, L) for p in R]
    actual = max(map(abs, r))
    require(actual <= price < cap, "full graph bound and original allowance")
    odd = int(R[n][0]) % 2 == 1
    require(r[n] % 2 == int(odd), "specialization preserves the character")
    excess = None
    if need_odd:
        require(odd, "specified odd constant")
        exps = [u(n+1-k) for k in cols]
        den = max(exps)
        head = sum(a*8**e*9**(den-e) for a, e in zip(r, exps))
        alpha = v2(head)
        beta = min(v2(a)+3*e for a, e in zip(r, exps) if a)
        require(alpha == beta == 3*u(1-c), "exact first-tail valuation")
        excess = alpha-beta
        if n == 6 and name == "tm":
            shifted = [a*8**20 for a in r]
            head2 = sum(a*8**e*9**(den-e) for a, e in zip(shifted, exps))
            beta2 = min(v2(a)+3*e for a, e in zip(shifted, exps) if a)
            require(v2(head2) == alpha+60 and beta2 == beta+60,
                    "monomial shifts both valuations equally")
            require(shifted[n] % 2 == 0 and v2(head2)-beta2 == 0,
                    "oddness changes while excess stays zero")
    constants = sum((int(R[n+j][0]) % 2) << j for j in range(len(cols)-n))
    return dict(n=n, word=name, degree=L, free_height_bits=Hf.bit_length(),
                graph_price_bits=price.bit_length(), actual_bits=actual.bit_length(),
                allowance_bits=cap.bit_length(), odd=odd, excess=excess,
                strict=L <= 5*n*n//2 and Hf <= 2**(7*n*n//2),
                constants=constants, ambient=len(cols)-n)


def pole_check(data):
    c, cols, A, piv, free, _ = setup(6, "fixture", data["word"])
    require(data["n"] == 6 and c == 4 and cols == data["columns"],
            "pole fixture terminal support")
    require(all(b == (1-j % 2 if j in (98, 99) else j % 2)
                for j, b in enumerate(data["word"])), "one fixed defective word")
    R, g = [P(p) for p in data["R"]], [P(p) for p in data["g"]]
    num = [P(p) for p in data["numerator"]]
    require(len(R) == len(cols) and len(g) == len(free) and len(num) == len(piv),
            "pole vector dimensions")
    D = Y**6*(1-Y**4)*(1-Y**8)
    require(D == P(data["D"]), "exact Gaussian denominator")
    require(relation(A, R), "pole fixture original equations")
    require(all(R[k] == (Y-1)*v for k, v in zip(free, g)), "integral free quotient")
    require(all((Y-1)*v == -D*R[k] for k, v in zip(piv, num)),
            "exact numerator identity")
    require([int(R[k](1)) for k in piv] == [-1, 2, -1], "nonzero pole residue")
    for row in A:
        require(sum((row[k]*v for k, v in zip(piv, num)), P())
                == D*sum((row[k]*v for k, v in zip(free, g)), P()),
                "all cleared Gaussian equations")
    require(all(not p % Y**6 for p in num), "monomial divisibility")
    require(all(not p % (Y-1) and p % (Y-1)**2 for p in num),
            "numerator has exactly one factor at one")
    require(any(p % D for p in num), "full divisibility is false")
    require(max(p.degree() for p in R) == 84 and max(p.degree() for p in g) == 83,
            "pole certificate degrees")


def degree_check(data):
    _, cols, A, piv, free, _ = setup(6, "p1010010101")
    g, num = [P(p) for p in data["g"]], [P(p) for p in data["numerator"]]
    require(len(g) == len(free) and len(num) == len(piv), "degree fixture dimensions")
    d = (1-Y**4)*(1-Y**8)
    require(P(data["D"]) == Y**6*d, "degree fixture denominator")
    RC = [P() for _ in cols]
    for k, p in zip(piv, num):
        require(not p % Y**6, "monomial cleared integrally")
        RC[k] = -p//Y**6
    for k, p in zip(free, g):
        RC[k] = d*p
    require(relation(A, RC), "cleared relation before any polynomial division")
    require(int(g[free.index(6)][0]) % 2, "odd new free constant")
    require((max(p.degree() for p in g), max(p.degree() for p in num),
             max(p.degree() for p in RC)) == (35, 61, 55), "exact degree counterexample")
    require(55 > 35+12, "free degree plus multiplier is insufficient")
    require(all(not p % (1-Y) for p in RC), "universal common factor")
    reduced = [p//(1-Y) for p in RC]
    require(max(p.degree() for p in reduced) == 54 and int(reduced[6][0]) % 2,
            "one-factor cancellation preserves oddness and saves one degree")
    require(relation(A, reduced), "reduced original relation")


def controls():
    for multiplier, sign, start in [(3, -1, 1), (3, -1, 5), (3, -1, 17),
                                    (5, 1, 1), (5, 1, 13)]:
        x, orbit = start, []
        for _ in range(100):
            orbit.append(x)
            x = (multiplier*x+sign)//2 if x % 2 else x//2
            require(x > 0, "positive native control")
            if x == start:
                break
        else:
            raise ValueError("control cycle did not close")
        require(len(set(orbit)) == len(orbit), "primitive control cycle")
    require(2**524 > 3**330 and 2**524 < 5**330, "multiplier-sensitive full margin")
    for t in (3, 6, 9):
        d = P([1])
        for j in range(1, t):
            d *= 1-Y**(4*j)
        require(not d % (1-Y), "universal divisor")
        d //= 1-Y
        require(d[0] == 1 and d.degree() == 2*t*(t-1)-1, "cleared multiplier degree")
        require(sum(abs(int(a)) for a in d) <= 2**t, "multiplier coefficient norm")
        for den in (9, 25):
            require(scaled_value(d, d.degree(), den) % 2, "odd multiplier specialization")
