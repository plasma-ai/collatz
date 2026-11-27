"""Exact arithmetic shared by the rectification evidence."""
from fractions import Fraction
from itertools import combinations


def require(ok, label):
    """Keep evidence checks active with or without Python optimization."""
    if not ok:
        raise ValueError(label)


def low(n):
    return n & -n


def valuation(n):
    require(n != 0, "valuation has a nonzero input")
    return low(abs(n)).bit_length() - 1


def rho(word):
    value = total = 0
    for exponent in word:
        value = 3 * value + (1 << total)
        total += exponent
    return value


def compositions(length, total):
    for cuts in combinations(range(1, total), length - 1):
        points = (0, *cuts, total)
        yield tuple(points[i + 1] - points[i] for i in range(length))


def primitive_period(word):
    return next(
        p for p in range(1, len(word) + 1)
        if len(word) % p == 0
        and all(word[i] == word[(i + p) % len(word)] for i in range(len(word)))
    )


def profile(word, forcing=1):
    """Keep unit rational coordinates distinct from the scaled ordinary source."""
    word = tuple(word)
    length = len(word)
    require(length % 2 == sum(word) % 2 == 0, "even source dimensions")
    t, a = length // 2, sum(word) // 2
    D, M = (1 << a) - 3**t, (1 << a) + 3**t
    require(D > 0, "positive source conductor")
    xu = [Fraction(rho(word[i:] + word[:i]), D * M) for i in range(length)]
    x = [forcing * v for v in xu]
    h = [sum((word + word)[i:i + t]) - a for i in range(length)]
    ell, r = [max(-v, 0) for v in h], [max(v, 0) for v in h]
    H = [abs(v) for v in h]
    alpha = [word[i] + ell[i] - ell[(i + 1) % length] for i in range(length)]
    P = [(1 << ell[i]) * xu[i] for i in range(length)]
    Q = [(1 << r[i]) * xu[(i + t) % length] for i in range(length)]
    S, U = [p + q for p, q in zip(P, Q)], [p - q for p, q in zip(P, Q)]
    A = [sum(alpha[:j]) for j in range(t + 1)]
    c = [3**(t - 1 - j) * (1 << A[j]) for j in range(t)]
    s = [1 if v >= 0 else -1 for v in h]
    F = sum(c[j] * (1 + (1 << H[j])) for j in range(t))
    g = sum(c[j] * s[j] * ((1 << H[j]) - 1) for j in range(t))
    require(alpha[:t] == alpha[t:] and min(alpha) > 0, "positive periodic alpha")
    require(sum(alpha[:t]) == a, "normalized exponent total")
    require(D * S[0] == F and M * U[0] == g, "both conductor equations")
    for i in range(length):
        j = (i + 1) % length
        require((1 << word[i]) * xu[j] == 3 * xu[i] + 1, "unit rational source")
        require((1 << alpha[i]) * P[j] == 3 * P[i] + (1 << ell[i]), "P recurrence")
        require((1 << alpha[i]) * Q[j] == 3 * Q[i] + (1 << r[i]), "Q recurrence")
        require(S[(i + t) % length] == S[i], "periodic S")
        require(U[(i + t) % length] == -U[i], "antiperiodic U")
    return dict(word=word, t=t, a=a, D=D, M=M, xu=xu, x=x, h=h, ell=ell,
                r=r, H=H, alpha=alpha, P=P, Q=Q, S=S, U=U, A=A, c=c, s=s, F=F, g=g)


def target(p, q, forcing=1):
    t, D = p["t"], p["D"]
    v = [p["alpha"][i] + q[(i + 1) % t] - q[i] for i in range(t)]
    require(min(v) > 0 and sum(v) == p["a"], "legal target word")
    N = forcing * sum(c * (1 << z) for c, z in zip(p["c"], q))
    require(N == forcing * (1 << q[0]) * rho(v), "height-word numerator identity")
    R = [Fraction(N, D)]
    for i in range(t):
        R.append((3 * R[-1] + forcing * (1 << q[i])) / (1 << p["alpha"][i]))
    require(R[-1] == R[0] and min(R) > 0, "positive complete rational target")
    y = [R[i] / (1 << q[i]) for i in range(t)]
    ordinary = N % D == 0
    require(all(z.denominator == 1 for z in R) == ordinary, "full target R integrality")
    require(all(z.denominator == 1 for z in y) == ordinary, "full target y integrality")
    if ordinary:
        require(all(z.numerator % 2 for z in y), "ordinary target is odd")
        for i in range(t):
            require(valuation(3 * int(y[i]) + forcing) == v[i], "exact target valuations")
        period = primitive_period(v)
        require(period <= t, "primitive target odd period")
        require(sum(v[:period]) <= p["a"], "primitive target shortcut period")
    return v, N, R


def splice(A, B, cut):
    mask = (1 << cut) - 1
    return (A & ~mask) | (B & mask)


def band_values(A, B):
    width = max(A, B).bit_length()
    out = set()
    for donor, other in ((A, B), (B, A)):
        for lo in range(width + 1):
            for hi in range(lo, width + 1):
                mask = ((1 << hi) - 1) ^ ((1 << lo) - 1)
                out.add((donor & ~mask) | (other & mask))
    return out


def inverse_options(Z, alpha, H, forcing=1, multiplier=3):
    out = []
    for q in range(H + 1):
        numerator = (Z << alpha) - forcing * (1 << q)
        if numerator <= 0 or numerator % multiplier:
            continue
        R = numerator // multiplier
        if valuation(R) == q:
            require((Z << alpha) == multiplier * R + forcing * low(R), "inverse edge")
            out.append((q, R))
    return out


def digit_prefix(R, q, width):
    """Verify all binary full-adder columns of an odd-denominator rational."""
    modulus = 1 << (width + 2)
    bits = R.numerator * pow(R.denominator, -1, modulus) % modulus
    result = 3 * R + (1 << q)
    out = result.numerator * pow(result.denominator, -1, modulus) % modulus
    carry, carries, states = 0, [], []
    for k in range(width):
        bit = (bits >> k) & 1
        previous = (bits >> (k - 1)) & 1 if k else 0
        carries.append(carry)
        states.append(previous + carry)
        total = bit + previous + int(k == q) + carry
        require(total % 2 == ((out >> k) & 1), "unit full-adder column")
        carry = total // 2
        require(carry in (0, 1), "unit binary carry alphabet")
    require(all(s in (0, 1, 2) for s in states), "unit complete interface alphabet")
    return bits & ((1 << width) - 1), carries, states
