"""Two-site full-modulus joins and symbolic canonical seed costs."""

from collections import defaultdict
from fractions import Fraction
from math import gcd

from .core import affine, canon, check, integral, phase, words


def same_map(b, c, g):
    ab, sb, qb = affine(b)
    ac, sc, qc = affine(c)
    return (ab * qc - ac * qb) % g == 0 and (sb * qc - sc * qb) % g == 0


def local_family(b, n, k, g):
    return [(w, affine(w)[1]) for w in words(n, k) if same_map(b, w, g)]


def seed_exponent(u, d):
    a, s, q = affine(u)
    k = u.count("1")
    check(k > 0 and u[0] == "1", "odd-start nonempty replacement")
    modulus = 3
    residue = next(e for e in range(2) if pow(2, e, 3) == d * s % 3)
    period = 2
    for _ in range(1, k):
        modulus *= 3
        options = [residue + i * period for i in range(3)]
        residue = next(e for e in options if pow(2, e, modulus) == d * s % modulus)
        period *= 3
    floor = max(len(u), (a + d * s).bit_length())
    e = residue + max(0, (floor - residue + period - 1) // period) * period
    check(e >= floor and pow(2, e, a) == d * s % a, "canonical exponent")
    return dict(
        U=u,
        exponent=e,
        A=a,
        dS=d * s,
        Q=q,
        seed=f"(2^{e}-{d * s})/{a}",
        endpoint_exponent=e - len(u),
    )


def symbolic_peak(u, d, e):
    a, s, q = affine(u)
    forms = []
    for j in range(len(u) + 1):
        aj, sj, qj = affine(u[:j])
        forms.append((aj, d * (a * sj - aj * s), a * qj, j))

    def compare(v, w):
        leading = v[0] * w[2] - w[0] * v[2]
        constant = v[1] * w[2] - w[1] * v[2]
        if not leading:
            return (constant > 0) - (constant < 0)
        check(e > abs(constant).bit_length(), "symbolic large seed comparison")
        return (leading > 0) - (leading < 0)

    best = forms[0]
    for f in forms[1:]:
        if compare(f, best) > 0:
            best = f
    return dict(
        prefix_length=best[3],
        numerator_power_coefficient=best[0],
        numerator_constant=best[1],
        denominator=best[2],
        exponent=e,
        expression=f"({best[0]}*2^{e}+({best[1]}))/{best[2]}",
    )


def solve_layout(layout, d, G, M):
    b1, r1, b2, r2, c1, c2 = layout
    ws = b1 + r1 + b2 + r2
    at, st, qt = affine(c1 + r1 + c2 + r2)
    D = qt - at
    N = D // gcd(D, d)
    check(N % G == 0 and integral(ws, offset=d), "full source and target interface")
    H = N // G
    f1 = local_family(b1, len(c1), c1.count("1"), G)
    f2 = local_family(b2, len(c2), c2.count("1"), G)
    check(f1 and f2, "nonempty local classes")
    a1, _, q1 = affine(c1)
    a2, _, q2 = affine(c2)
    ar1, sr1, qr1 = affine(r1)
    ar2, sr2, qr2 = affine(r2)
    l1 = ar2 * a2 * ar1
    l2 = ar2 * q1 * qr1
    s10 = f1[0][1]
    s20 = f2[0][1]
    S0 = l1 * s10 + ar2 * a2 * q1 * sr1 + l2 * s20 + q1 * qr1 * q2 * sr2
    check(S0 % G == 0, "structural common-factor payment")
    table = defaultdict(list)
    for v, s in f2:
        check((s - s20) % G == 0, "local normalized intercept")
        table[l2 * ((s - s20) // G) % H].append(v)
    accepted = []
    pay = 0
    seen = set()
    paid_pairs = []
    residues = set()
    for _, s1 in f1:
        for _, s2 in f2:
            residues.add(
                (S0 // G + l1 * ((s1 - s10) // G) + l2 * ((s2 - s20) // G)) % H
            )
    for u, s in f1:
        check((s - s10) % G == 0, "local normalized intercept")
        key = (-S0 // G - l1 * ((s - s10) // G)) % H
        for v in table[key]:
            w = u + r1 + v + r2
            check(affine(w)[1] % N == 0, "full cofactor join")
            check(integral(w, offset=d), "native output")
            pay += 1
            xs = phase(w, offset=d)
            paid_pairs.append(
                dict(
                    word=w,
                    minimum=str(min(xs)),
                    maximum=str(max(xs)),
                    strict_height=max(xs) < M,
                )
            )
            if min(xs) <= 0 or max(xs) >= M or canon(w) == canon(ws):
                continue
            if canon(w) == canon("10" * (len(w) // 2)):
                continue
            if canon(w) in seen:
                continue
            seen.add(canon(w))
            accepted.append(
                dict(
                    word=w,
                    minimum=int(min(xs)),
                    maximum=int(max(xs)),
                    phases=[int(x) for x in xs],
                    C1=u,
                    C2=v,
                    local_coordinates=[
                        (affine(u)[1] - s10) // G,
                        (affine(v)[1] - s20) // G,
                    ],
                    least_period=next(
                        i
                        for i in range(1, len(w) + 1)
                        if len(w) % i == 0 and w == w[:i] * (len(w) // i)
                    ),
                    cofactor_quotient=affine(w)[1] // N,
                )
            )
    accepted.sort(key=lambda x: x["maximum"])
    out = dict(
        source_word=ws,
        source_phases=[int(x) for x in phase(ws, offset=d)],
        source_maximum=M,
        offset=d,
        B1=b1,
        R1=r1,
        B2=b2,
        R2=r2,
        local_signatures=[(len(c1), c1.count("1")), (len(c2), c2.count("1"))],
        D=D,
        N=N,
        G=G,
        H=H,
        local_sizes=[len(f1), len(f2)],
        total_pairs=len(f1) * len(f2),
        full_paid_pairs=pay,
        paid_pairs=paid_pairs,
        cofactor_residues=len(residues),
        first_missing_residue=next((i for i in range(H) if i not in residues), None),
        base_replacements=[f1[0][0], f2[0][0]],
        base_intercepts=[s10, s20],
        accepted=accepted,
        coefficients=[l1, l2],
        S0_over_G=S0 // G,
    )
    if accepted:
        best = accepted[0]
        w = best["word"]
        xs = best["phases"]
        cut = xs.index(min(xs))
        w = w[cut:] + w[:cut]
        check(w[-1] == "0", "minimum predecessor even")
        u = w[:-1]
        rec = seed_exponent(u, d)
        z = best["minimum"]
        h = M // 2 - z
        a, s, q = affine(u)
        delta = 2 * q - a
        J = q * M - a * (M // 2) - d * s
        check(J == delta * h and h > 0, "signed splice")
        prefixes = []
        for j in range(len(u) + 1):
            aj, sj, qj = affine(u[:j])
            prefixes.append(dict(j=j, word=u[:j], A=aj, dS=d * sj, Q=qj))
        rec.update(
            R="0",
            m=M,
            n=M // 2,
            Z=z,
            h=h,
            Delta=delta,
            J=J,
            carry=f"({z}-seed)/{q}",
            prefix_phase_forms=prefixes,
        )
        intervals = []
        for j in range(len(u)):
            aj, sj, qj = affine(u[:j])
            cj = Fraction(aj * (M // 2) + d * sj, qj)
            bj = Fraction(aj, qj)
            intervals.append(((cj - M) / bj, cj / bj))
        intervals.append((Fraction(0), Fraction(M, 2)))
        lo = max(i[0] for i in intervals)
        hi = min(i[1] for i in intervals)
        check(lo < h < hi, "complete signed height interval")
        rec["signed_height_interval"] = [str(lo), str(hi)]
        rec["whole_prefix_cost"] = symbolic_peak(u, d, rec["exponent"])
        out["ordinary_seed_certificate"] = rec
    return out


def joint_rectangle(layout, d, M):
    """No independent local residue constraints: join the complete numerator."""
    b1, r1, b2, r2, c1, c2 = layout
    a1, s1, q1 = affine(c1)
    a2, s2, q2 = affine(c2)
    ar1, sr1, qr1 = affine(r1)
    ar2, sr2, qr2 = affine(r2)
    D = qr2 * q2 * qr1 * q1 - ar2 * a2 * ar1 * a1
    N = D // gcd(D, d)
    l1 = ar2 * a2 * ar1
    l2 = ar2 * q1 * qr1
    const = ar2 * a2 * q1 * sr1 + q1 * qr1 * q2 * sr2
    fs1 = [(w, affine(w)[1]) for w in words(len(c1), c1.count("1"))]
    fs2 = [(w, affine(w)[1]) for w in words(len(c2), c2.count("1"))]
    tab = defaultdict(list)
    for w, s in fs2:
        tab[l2 * s % N].append(w)
    paid = []
    unit_paid = 0
    for u, s in fs1:
        for v in tab[(-const - l1 * s) % N]:
            w = u + r1 + v + r2
            check(integral(w, offset=d), "joint native integrality")
            S = affine(w)[1]
            unit_paid += S % D == 0
            xs = phase(w, offset=d)
            least = next(
                i
                for i in range(1, len(w) + 1)
                if len(w) % i == 0 and w == w[:i] * (len(w) // i)
            )
            paid.append(
                dict(
                    word=w,
                    minimum=str(min(xs)),
                    maximum=str(max(xs)),
                    least_period=least,
                    strict_height=max(xs) < M,
                    unit_residue=S % D,
                    source_factor_residue=S % 1631,
                    separate_local_matches=same_map(b1, u, 7) and same_map(b2, v, 7),
                )
            )
    return dict(
        D=D,
        N=N,
        domain_sizes=[len(fs1), len(fs2)],
        full_native_pairs=len(paid),
        full_unit_pairs=unit_paid,
        paid=paid,
    )
