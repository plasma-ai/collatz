"""Exact finite P5 residue and exponent checks; no asymptotic conclusion."""

import itertools
import json
from collections import Counter
from fractions import Fraction
from pathlib import Path

ROOT = next(p for p in Path(__file__).resolve().parents
            if (p / "pyproject.toml").is_file() and (p / "wiki").is_dir())


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def v2(x):
    require(x != 0, "valuation of zero")
    return (abs(x) & -abs(x)).bit_length() - 1


def data(word):
    T = O = E = 0
    for d in word:
        E = 3**d * E + 2 ** (T + d)
        T += d + 1
        O += d
    return T, O, E


def dlog3_even(u, precision):
    """kappa mod 2^precision, for u in 1+8 Z_2."""
    require(u % 8 == 1, "even exponent subgroup")
    k = 0
    for i in range(1, precision):
        m = 1 << (i + 3)
        if pow(3, k, m) != u % m:
            k += 1 << i
        require(pow(3, k, m) == u % m, "exact logarithm lift")
    return k


def kappaw(word, precision):
    T, O, E = data(word)
    m = 1 << (precision + 2)
    U = (1 - 22 * E * pow(7 * 3**O, -1, m)) % m
    return dlog3_even(U, precision)


def log3_over4(precision):
    # log(3)=log(9)/2, so log(3)/4 = log(1+8)/8.
    # The j-th term has valuation 3j-3-v2(j).
    modulus = 1 << precision
    result = 0
    for j in range(1, precision + 5):
        e = v2(j)
        shift = 3 * j - 3 - e
        if shift < precision:
            term = (1 << shift) * pow(j >> e, -1, modulus)
            result += term if j % 2 else -term
    return result % modulus


def lift_tests():
    # Test the exact terminal-cylinder equivalence on formal words and seeds.
    terminal_checks = 0
    for length in range(1, 6):
        for w in itertools.product((2, 3), repeat=length):
            T, O, E = data(w)
            for z in range(1, 1025):
                quotient, rem = divmod(3**O * z + E, 1 << T)
                terminal = rem == 0 and quotient >= 4 and v2(quotient) in (2, 3)
                y = z
                actual = True
                for d in w:
                    if y < 4 or v2(y) != d:
                        actual = False
                        break
                    y = (3**d * y + 2**d) >> (d + 1)
                actual = actual and y >= 4 and v2(y) in (2, 3)
                require(actual == terminal, "terminal-cylinder equivalence")
                terminal_checks += 1

    # A new local phase law for normalized logarithm increments.
    # If A=T+d+1 and A-1 >= r, higher logarithm terms disappear mod 2^r.
    phase_checks = 0
    rows = []
    r = 8
    modulus = 1 << r
    L = log3_over4(r)
    for length in range(2, 8):
        for w in itertools.product((2, 3), repeat=length):
            T, O, E = data(w)
            for d in (2, 3):
                A = T + d + 1
                if A - 1 < r:
                    continue
                precision = A - 2 + r
                ka = kappaw(w, precision)
                kb = kappaw(w + (d,), precision)
                delta = (kb - ka) % (1 << precision)
                require(v2(delta) == A - 2, "increment exact order")
                normalized = (delta >> (A - 2)) % modulus
                Uw = (1 - 22 * E * pow(7 * 3**O, -1, modulus)) % modulus
                expected = -11 * pow(7 * pow(3, O + d, modulus) * Uw * L, -1, modulus)
                require(normalized == expected % modulus, "local phase law")
                phase_checks += 1
                if w in ((2, 3, 2), (3, 2, 3)):
                    rows.append(dict(word=w, d=d, T=T, O=O,
                                     normalized_increment=normalized))

    # Test the overly strong assertion that the current low state alone
    # determines a remote kappa digit. Compare words at the SAME T and O.
    collision = None
    low = 4
    seen = {}
    for length in range(3, 11):
        for w in itertools.product((2, 3), repeat=length):
            T, O, E = data(w)
            kap = kappaw(w, T + 5)
            D = 22 * E - 7 * 3**O
            state = (T, O, D % (1 << low), kap % (1 << low))
            remote = (kap >> T) & 7
            if state in seen and seen[state][1] != remote:
                prev, val = seen[state]
                collision = dict(low_bits=low, state=state,
                                 word1=prev, word2=w,
                                 remote_bits1=val, remote_bits2=remote)
                break
            seen[state] = (w, remote)
        if collision:
            break
    require(collision is not None, "specific low-state model is falsified")
    print(json.dumps(dict(terminal_checks=terminal_checks,
                          local_phase_checks=phase_checks,
                          log3_over4_mod256=L, phase_examples=rows,
                          remote_digit_collision=collision)), flush=True)


def in_D(z):
    return z >= 4 and (z & 15) in (4, 8, 12)


def future_until(z, threshold):
    T = 0
    w = []
    while in_D(z) and T < threshold:
        d = v2(z)
        y = (3**d * z + (1 << d)) >> (d + 1)
        if not in_D(y):
            return T, tuple(w), True
        w.append(d)
        T += d + 1
        z = y
    return T, tuple(w), False


def past(z):
    O = 0
    word = []
    while True:
        for d in (3, 2):
            numerator = (1 << d) * (2 * z - 1)
            y, r = divmod(numerator, 3**d)
            if r == 0 and y >= 4:
                z = y
                O += d
                word.append(d)
                break
        else:
            return O, z, tuple(reversed(word))


def threshold(z):
    upper = 1 << z.bit_length()
    p, k = 1, 0
    while p <= upper:
        p *= 3
        k += 1
    return k


def band(b):
    """Enumerate past candidates, then test their ACTUAL full futures.

    All suffix words with total O in [K,K+2] and O-first_letter<K
    are included. Their least residues modulo 3^O cover the band because
    3^O > 2^(b+1). Duplicate points are removed, and greedy past is checked.
    """
    lo, hi = 1 << b, 1 << (b + 1)
    K = threshold(lo)
    pow3 = [3**i for i in range(K + 3)]
    inverses = {(O, d): pow(1 << (d + 1), -1, pow3[O])
                for O in range(2, K + 3) for d in (2, 3)}
    stack = [(0, 0, 0, 0)]  # O, residue, first letter, length
    candidates = Counter()
    words = 0
    while stack:
        O, residue, first, length = stack.pop()
        if O >= K:
            if O - first < K:
                words += 1
                if lo <= residue < hi and in_D(residue):
                    candidates[residue] += 1
        if O + 2 > K + 2:
            continue
        for d in (2, 3):
            oo = O + d
            if oo > K + 2:
                continue
            r = ((3**d * residue + (1 << d)) * inverses[(oo, d)]) % pow3[oo]
            stack.append((oo, r, first or d, length + 1))
    hist = Counter()
    word_hist = Counter()
    full_hits = []
    tight = []
    maximum = None
    for z in sorted(candidates):
        O, root, w = past(z)
        require(O >= K, "enumerated past is an actual positive history")
        T, fw, exited = future_until(z, b + 1)
        hist[T] += 1
        word_hist[T] += candidates[z]
        if maximum is None or T > maximum["future_time"]:
            maximum = dict(z=z, root=root, past_word=w,
                           future_time=T, future_word=fw, exited=exited)
        if T >= b + 1:
            full_hits.append(z)
        d = w[-1]
        pred = (1 << d) * (2 * z - 1) // 3**d
        s, kap, delta = O - K, K - threshold(pred), b - (pred.bit_length() - 1)
        if s == 0 and kap == delta and 0 <= kap <= delta <= 1 and s < d - kap:
            if len(tight) < 3:
                tight.append(dict(z=z, root=root, word=w, future_time=T,
                                  guard=[s, d, kap, delta, v2(z)]))
    if b <= 16:
        brute = {z for z in range(lo, hi) if in_D(z) and past(z)[0] >= K}
        require(set(candidates) == brute, "independent exhaustive band cover")
    record = dict(b=b, K=K, phase_ratio_numerator=pow3[K],
                  phase_ratio_denominator=hi, formal_words=words,
                  past_count=len(candidates), full_joint_count=len(full_hits),
                  past_word_mass=sum(candidates.values()),
                  largest_multiplicity=max(candidates.values(), default=0),
                  word_future_histogram=dict(sorted(word_hist.items())),
                  full_hits=full_hits, future_histogram=dict(sorted(hist.items())),
                  longest=maximum, tight_guard_witnesses=tight)
    print(json.dumps(record), flush=True)


def controls():
    # f_d(z)=(q^d z+c*2^d)/2^(d+1), z=(q-2)x+c.
    for q, c, x, w in ((3, -1, 5, (2, 2, 2)),
                       (5, 1, 4914589, (3, 3, 2, 2, 2, 3))):
        z = (q - 2) * x + c
        initial = z
        T = O = E = 0
        cuts = [(0, 0, 0, z)]
        for d in w:
            require(v2(z) == d, "literal control depth")
            for _ in range(d):
                require(x % 2 == 1, "literal odd control step")
                x = (q * x + c) // 2
            require(x % 2 == 0, "literal even control step")
            x //= 2
            E = q**d * E + c * (1 << (T + d))
            T += d + 1
            O += d
            z = (q - 2) * x + c
            require((1 << T) * z == q**O * initial + E, "control affine identity")
            cuts.append((T, O, E, z))
        for i, a in enumerate(cuts):
            for b in cuts[i+1:]:
                dt, do = b[0] - a[0], b[1] - a[1]
                e = (1 << dt) * b[3] - q**do * a[3]
                require(b[2] == q**do * a[2] + (1 << a[0]) * e,
                        "control multi-cut identity")
        print(json.dumps(dict(control=[q, c], start=initial, end=z,
                              word=w, pairs=len(cuts)*(len(cuts)-1)//2)), flush=True)


def tail_tests():
    r = 8
    L = log3_over4(r)
    tests = 0
    records = []
    for a in (40806, 1778076):
        k = 3 * a + 2
        power = 3**k
        z = 7 * (power - 1) // 22
        T = O = E = 0
        w = ()
        out = []
        while in_D(z):
            d = v2(z)
            if T >= 2 and T + 2 * d >= r:
                precision = T - 1 + r
                kap = kappaw(w, precision)
                diff = (kap - k) % (1 << precision)
                require(diff % (1 << (T - 1)) == 0, "normalized tail integral")
                q = diff >> (T - 1)
                expected = -11 * z * pow(7 * pow(3, k + O, 1 << r) * L, -1, 1 << r)
                require(q == expected % (1 << r), "tail conjugacy")
                out.append(dict(T=T, O=O, d=d, q_mod256=q, y_mod256=z % 256))
                tests += 1
            y = (3**d * z + 2**d) >> (d + 1)
            if not in_D(y):
                break
            w += (d,)
            E = 3**d * E + (1 << (T + d))
            T += d + 1
            O += d
            z = y
        records.append(dict(a=a, tail_cuts=out))
    assets = ROOT / Path("wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/terminal_bank/evidence/assets")
    controls = []
    for name in ("weak_fake.json", "strong_fake.json"):
        record = json.loads((assets / name).read_text())
        U, k = int(record["U_hex"], 16), record["k_scale"]
        delta = U - 3**k
        require(delta != 0, "non-power control")
        controls.append(dict(name=name, k=k, agreement_bits=v2(delta)))
    # Same legal cylinder, but a cut-value certificate detects prime support.
    k = 470
    P = 3**k
    P1 = P + 22 * (1 << 8)
    z = 7 * (P - 1) // 22
    z1 = 7 * (P1 - 1) // 22
    require(v2(z) == v2(z1) == 2, "same initial depth")
    y, y1 = (9*z+4)//8, (9*z1+4)//8
    require(v2(y) == v2(y1) == 2, "same terminal depth")
    require(P % 128 == P1 % 128, "same terminal power residue")
    require(P1 % 3 != 0, "prime support distinguishes the cut data")
    print(json.dumps(dict(tail_conjugacy_checks=tests, powers=records,
                          nonpower_controls=controls,
                          certificate_counterexample=dict(k=k, power_increment=22*(1<<8),
                            word=[2], terminal_depth=2, power_mod128=P%128,
                            shifted_power_mod3=P1%3))), flush=True)


def coverage_tests(rows):
    out = []
    for rec in rows:
        for point in [rec["longest"]] + rec["tight_guard_witnesses"]:
            if point is None:
                continue
            z, root = point["z"], point["root"]
            w = tuple(point.get("past_word", point.get("word")))
            for length in range(1, len(w)+1):
                if len(w) % length == 0 and w[:length] * (len(w)//length) == w:
                    u, n = w[:length], len(w)//length
                    break
            t, o, E = data(u)
            Q = 3**o - 2**t
            C, rem = divmod(Q*root + E, 1 << (n*t))
            require(rem == 0 and C > 0, "integer periodic-family coefficient")
            require(Q*z+E == C*3**(n*o), "same power endpoint")
            require(Q*root+E == C*2**(n*t), "same root")
            if n == 1:
                require(C == z - root, "uncompressed coefficient cost")
            out.append(dict(b=rec["b"], z=z, root=root, primitive_period=u, n=n,
                            C=C, C_bits=C.bit_length(), endpoint_bits=z.bit_length(),
                            power_bits=(3**(n*o)).bit_length(), Q=Q,
                            t=t, o=o, E=E))
    print(json.dumps(dict(coverage_fixtures=out)), flush=True)

    # Positive finite realizers for two formal H2 grammars outside P5.
    # No claim that one ordinary integer realizes either infinite tape.
    for label, word, anchors in (
        ("constant_four", (4,) * 12, tuple(range(12))),
        ("deep_buffers", tuple(d for D in range(4, 13) for d in ([2]*D + [D])),
         tuple(sum(D+1 for D in range(4, DD)) for DD in range(4, 13))),
    ):
        T, O, E = data(word)
        modulus = 1 << (T + 3)
        z = ((1 << (T + 2)) - E) * pow(3**O, -1, modulus) % modulus
        require(z > 0, "positive finite realizer")
        initial = z
        depth_tape = []
        times = []
        for d in word:
            require(v2(z) == d, "literal finite depth word")
            times.append(len(depth_tape))
            depth_tape.extend(range(d, 0, -1))
            depth_tape.append(0)
            z = (3**d*z + (1 << d)) >> (d + 1)
        require(v2(z) == 2, "specified finite terminal depth")
        depth_tape.append(2)
        for j in anchors:
            t = times[j]
            require(all(3*depth_tape[s] - 2*(s-t) <= 3*depth_tape[t]
                        for s in range(t, len(depth_tape))), "finite pd-cone check")
        print(json.dumps(dict(formal_coverage_test=label,
                              initial_z=initial, initial_bits=initial.bit_length(),
                              time=T, odd_count=O, literal_blocks=len(word),
                              shallow_pd_cones_checked=len(anchors),
                              maximum_depth=max(word), terminal_depth=2,
                              infinite_ordinary_realizer_claimed=False)), flush=True)


def profiles(rows):
    # Exact Haar survival, conditional on the start lying in D.
    # Depths 2 and 3 have conditional weights 2/3 and 1/3, and the
    # image is Haar-uniform before the terminal-D test of mass 3/16.
    p = {j: Fraction(1) for j in range(-4, 1)}
    for T in range(1, 90):
        p[T] = p[T-3]/8 + p[T-4]/16
    records = []
    for rec in rows:
        if not rec["past_count"]:
            continue
        histogram = {int(t): n for t,n in rec["future_histogram"].items()}
        ratios = []
        for T in range(1, rec["b"]+2):
            count = sum(n for t,n in histogram.items() if t >= T)
            ratio = Fraction(count, rec["past_count"]) / p[T]
            ratios.append((ratio, T, count))
        ratio, T, count = max(ratios)
        word_ratio = ratio * Fraction(rec["past_count"], rec["formal_words"])
        word_histogram = {int(t): n for t,n in rec["word_future_histogram"].items()}
        mass_ratio, mass_time = max((Fraction(sum(n for t,n in word_histogram.items() if t >= T),
                                             rec["formal_words"]) / p[T], T)
                                    for T in range(1, rec["b"]+2))
        records.append(dict(b=rec["b"], past_count=rec["past_count"],
                            max_distortion=[ratio.numerator, ratio.denominator],
                            max_distortion_approx=float(ratio), at_time=T,
                            survivors=count, full_joint_count=rec["full_joint_count"],
                            formal_words=rec["formal_words"],
                            word_normalized_distortion=[word_ratio.numerator, word_ratio.denominator],
                            word_mass_distortion=[mass_ratio.numerator, mass_ratio.denominator],
                            word_mass_distortion_time=mass_time,
                            near_phase=20*rec["phase_ratio_numerator"] < 21*rec["phase_ratio_denominator"],
                            haar_at_full_time=[p[rec["b"]+1].numerator,
                                               p[rec["b"]+1].denominator]))
    print(json.dumps(dict(survival_profiles=sorted(records,key=lambda x:x["b"]),
                          conjectural_bound_tested="distortion <= 16 in listed bands only",
                          finite_test_passed=all(Fraction(*r["max_distortion"])<=16 for r in records))), flush=True)
