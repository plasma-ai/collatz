"""Exact finite tests: carry envelopes, literal decoder, and restart prices.

Envelope examples are intentionally NOT native orbit prefixes.  They refute
only the displayed relaxation.  Every native prefix is computed separately.
"""

from fractions import Fraction as F
from pathlib import Path

from .records import CASES, need


HERE = Path(__file__).resolve().parent


def v2(n):
    need(n > 0, "valuation domain")
    return (n & -n).bit_length() - 1


def trace(m, H, multiplier=3, sign=1):
    """Literal integer states; shifted E is for native 3x+1 only."""
    x, P, Q, E, o = m, 1, 1, 0, 0
    rows = []
    for u in range(H + 1):
        rows.append(dict(u=u, x=x, P=P, Q=Q, E=E, o=o))
        if u == H:
            break
        eps = x % 2
        if eps:
            x = (multiplier * x + sign) // 2
            P *= multiplier
            E *= multiplier
            o += 1
        else:
            x //= 2
            E += sign * Q
        Q *= 2
    return rows


def decode(u, o, E, base=3):
    """Decide exact shifted-carry membership with a forced run decoder.

    For 1^a 0 followed by a tail of o-a odd letters,
      E = 2^a 3^(o-a) + 2^(a+1) E_tail.
    v2(E)=a, so no branching or interval approximation is used.
    """
    word = []
    rounds = []
    while E:
        a = v2(E)
        if a > o or a >= u:
            return dict(valid=False, reason="run length or odd count",
                        decoded="".join(word), remainder=dict(u=u, o=o, a=a))
        odd_tail = o - a
        numerator = E // (1 << a) - base ** odd_tail
        rounds.append(dict(u=u, o=o, a=a, tail_numerator_nonnegative=numerator >= 0))
        if numerator < 0:
            return dict(valid=False, reason="negative residual carry",
                        decoded="".join(word), remainder=dict(u=u, o=o, a=a),
                        rounds=rounds)
        need(numerator % 2 == 0, "carry decoder parity")
        E = numerator // 2
        o = odd_tail
        u -= a + 1
        word.extend("1" * a + "0")
    if u != o:
        return dict(valid=False, reason="zero carry with an even letter remaining",
                    decoded="".join(word), remainder=dict(u=u, o=o), rounds=rounds)
    word.extend("1" * u)
    return dict(valid=True, word="".join(word), rounds=rounds)


def largest_power_three(target, upper):
    lo, hi = 0, upper + 1
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if 3 ** mid <= target:
            lo = mid
        else:
            hi = mid
    return lo, 3 ** lo


def ceil_fraction(q):
    return -(-q.numerator // q.denominator)


def envelope(m=27, k=32, u=4096, ell=4):
    prefix = trace(m, k)
    need(all(row["P"] >= row["Q"] for row in prefix), "literal prefix live")
    old = prefix[-1]
    gamma_k = F(old["Q"] * (old["x"] + 1), old["P"])
    lower, upper = gamma_k + F(1, 8), gamma_k + F(1, 4)
    Q = 1 << u
    o, P = largest_power_three(Q * (m + 1) * (u + 1), u)
    lam = F(P, Q)
    need(F((m + 1) * (u + 1), 3) < lam <= (m + 1) * (u + 1),
         "coefficient is in first-crossing band")
    spacing = 16 * 3 ** ell
    y = spacing * (ceil_fraction(lower * lam / spacing) + 1)
    gamma = F(y, 1) / lam
    need(lower < gamma < upper, "arbitrarily prescribed carry envelope")
    x = y - 1
    E = Q * y - P * (m + 1)
    need(E > 0 and m < Q, "positive source and positive carry")
    need(((-E * pow(P, -1, Q)) - 1) % Q == m,
         "the same least source, not a reset")
    D = (u + 1) * Q * (m + 1) - P
    D_next = (u + 5) * 16 * Q * (m + 1) - 81 * P
    need(D >= 0 and D_next < 0, "four odd steps spend the relaxed reserve")

    # A literal ell-step odd suffix before x and four odd steps after x.
    y_before = (1 << ell) * y // 3 ** ell
    need((1 << ell) * y == 3 ** ell * y_before, "suffix endpoint integrality")
    suffix = trace(y_before - 1, ell + 4)
    need(suffix[ell]["x"] == x, "suffix arrives at the chosen endpoint")
    need(all(row["x"] % 2 for row in suffix[:-1]), "literal past and future odd run")
    need(suffix[-1]["x"] + 1 == 81 * y // 16, "future block endpoint")
    need(E % (3 ** ell) == 0, "full suffix carry divisibility")

    # Preserve the complete known prefix, then summarize only the middle.
    L = u - k - ell
    b = o - old["o"] - ell
    need(0 < b < L, "middle odd and even counts")
    Pb, Qb = 3 ** b, 1 << L
    C = Qb * y_before - Pb * (old["x"] + 1)
    need(E == 3 ** ell * (Pb * old["E"] + old["Q"] * C),
         "complete prefix carry and exact suffix composition")
    need(F(C, Pb) == F(old["P"], old["Q"]) * (gamma - gamma_k),
         "the paid middle carry is in the prescribed positive band")
    need((1 << L) - (1 << b) <= C <= Pb * ((1 << (L - b)) - 1),
         "middle carry lies inside both exact fixed-count extreme bounds")

    dec = decode(u, o, E)
    need(not dec["valid"], "the relaxed witness is not a literal source orbit")
    actual = trace(m, min(u, 2 * k + 100))
    wanted = "".join(str(row["x"] % 2) for row in actual[:-1])
    need(wanted.startswith(dec["decoded"]), "forced decoder agrees until its rejection")
    return dict(m=m, k=k, u=u, ell=ell, o=o, x=x,
                gamma_prefix=str(gamma_k), gamma_band=[str(lower), str(upper)],
                gamma_float=float(gamma), lambda_float=float(lam),
                D_nonnegative=D >= 0, next_D_negative=D_next < 0,
                complete_prefix=True, literal_suffix_and_future=True,
                middle_extreme_bounds=True, decoder=dec,
                status="NOT a native full prefix; refutes only an interval summary")


def decoder_tests():
    total = 0
    for m, H in CASES + [(319804831, 200), (2 ** 384 - 5, 384)]:
        rows = trace(m, H)
        word = "".join(str(r["x"] % 2) for r in rows[:-1])
        for row in rows:
            dec = decode(row["u"], row["o"], row["E"])
            need(dec["valid"] and dec["word"] == word[:row["u"]],
                 (m, row["u"], "literal carry decoder"))
            total += 1
    # Full-word membership is different from source positivity.
    neg = trace(-5, 100)
    dec = decode(100, neg[-1]["o"], neg[-1]["E"])
    need(dec["valid"], "native negative-cycle carry remains a literal word")
    need(all(r["P"] >= r["Q"] for r in neg), "negative control coefficient survivor")
    five = trace(7, 24, multiplier=5)
    last = five[-1]
    five_dec = decode(24, last["o"], last["E"], base=5)
    need(five_dec["valid"] and five_dec["word"] ==
         "".join(str(row["x"] % 2) for row in five[:-1]),
         "literal carry decoder also works at native five")
    need(last["Q"] * (3 * last["x"] + 1) == last["P"] * 22 + last["E"],
         "native-five integer shifted admission")
    need(five[12]["P"] > 8 * 13 * five[12]["Q"], "native five fails SC")
    return dict(native_prefixes=total, negative_control_admitted=True,
                native_five_decoder_admitted=True, native_five_SC_fails_at=12)


def restart_tests():
    # General nonnegative source powers and nonnegative clock powers.
    # Integer powers keep these witnesses exact; the proof covers real powers.
    tests = []
    for alpha in [0, 1, 2, 4]:
        for theta in [0, 1, 2, 4]:
            H = 100
            factors = [F(3, 2) ** ((1 + alpha) * q)
                       * F(H - q + 1, H + 1) ** theta
                       for q in range(1, H + 1)]
            need(min(factors) > 1, (alpha, theta, "all restarted prices lose"))
            need(min(factors) == min(factors[0], factors[-1]), "log-concave endpoint minimum")
            tests.append(dict(alpha=alpha, theta=theta, H=H,
                              minimum=str(min(factors)), cut=factors.index(min(factors)) + 1))
    return tests
