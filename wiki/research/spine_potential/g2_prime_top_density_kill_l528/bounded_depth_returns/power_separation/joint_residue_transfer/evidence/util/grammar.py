"""Exact finite checks for the no-EE/no-EOE grammar and the fixed return alphabet."""

import json
from collections import Counter
from fractions import Fraction
from pathlib import Path

from .p5 import ROOT, data, in_D, require, threshold, v2


def p5_words(K):
    """(Odd count, least endpoint residue, chronological word)."""
    powers = [3**j for j in range(K + 3)]
    inv = {(j, d): pow(1 << (d + 1), -1, powers[j])
           for j in range(2, K + 3) for d in (2, 3)}
    stack = [(0, 0, ())]
    while stack:
        O, r, w = stack.pop()
        if O >= K and O - w[0] < K:
            yield O, r, w
        for d in (2, 3):
            if O + d <= K + 2:
                j = O + d
                rr = (3**d * r + (1 << d)) * inv[j, d] % powers[j]
                stack.append((j, rr, w + (d,)))


def inverse_threshold_words(z, K):
    out = []
    stack = [(z, 0, ())]
    while stack:
        y, O, rev = stack.pop()
        if O >= K:
            out.append(tuple(reversed(rev)))
            continue
        for d in (2, 3):
            r, rem = divmod((1 << d) * (2 * y - 1), 3**d)
            if not rem and r >= 4:
                stack.append((r, O + d, rev + (d,)))
    return sorted(out)


def multiplicity():
    rows = []
    for K in range(4, 33):
        representatives = {}
        for O, z, w in p5_words(K):
            # The application only retains z < 3^K.
            if 0 < z < 3**K and in_D(z):
                representatives.setdefault(z, []).append(w)
        require(all(len(ws) <= 2 for ws in representatives.values()), "multiplicity at most two")
        checked = 0
        if K <= 18:
            for z, ws in representatives.items():
                require(sorted(ws) == inverse_threshold_words(z, K), "independent complete inverse tree")
                checked += 1
        doubles = [(z, ws) for z, ws in representatives.items() if len(ws) == 2]
        for z, ws in doubles:
            w, v = sorted(ws, key=lambda w: sum(w))
            require(w[1:] == v[1:] and w[0] == 2 and v[0] == 3,
                    "only the oldest inverse step differs")
            require(K - sum(w[1:]) in (1, 2), "double crossing has one or two odds left")
        rows.append(dict(K=K, candidates=len(representatives), doubles=len(doubles),
                         independent_checks=checked,
                         example=doubles[0] if doubles else None))
    print(json.dumps(dict(multiplicity_checks=rows,
                          false_two_odds_only=dict(K=12, z=515336,
                              words=[[3, 2, 3, 3, 3], [2, 2, 3, 3, 3]]))), flush=True)


def shortcut_data(w, base=3, sign=1):
    T = O = A = 0
    for symbol in w:
        if symbol == "O":
            A *= base
            O += 1
        else:
            A += sign * (1 << T)
        T += 1
    return T, O, A


def canonical_past(z, K):
    """Unique candidate past for the language excluding EE and EOE."""
    y, O, rev = z, 0, ""
    while O < K:
        if y % 3 == 0:
            y = 2 * y // 3
            rev += "O"
            O += 1
        elif y % 3 == 2:
            y = 2 * y - 1
            rev += "E"
        else:
            return None
        if rev.endswith("EE") or rev.endswith("EOE"):
            return None
    w = rev[::-1]
    q = min(len(w) - len(w.rstrip("O")), 2)
    T, O, A = shortcut_data(w)
    require((1 << T) * z == 3**O * y + A and y >= 2,
            "ordinary positive canonical past")
    return w, q, y


def grammar_words(K):
    """Exactly K odd symbols, begins O, and forbids EE and EOE.

    An E can be placed after any of the K odd symbols, with no two
    neighboring placements. The first odd run may be a partial run.
    """
    p3 = [3**j for j in range(K + 1)]
    inv2 = [(p + 1) // 2 for p in p3]
    stack = [(0, 0, 2, "")]
    while stack:
        O, r, state, w = stack.pop()
        j = O + 1
        rr = 3 * r * inv2[j] % p3[j]
        qq = min(2, state + 1)
        ww = w + "O"
        branches = [(rr, qq, ww)]
        if qq == 2:
            branches.append(((rr + 1) * inv2[j] % p3[j], 0, ww + "E"))
        for rz, qz, wz in branches:
            if j == K:
                yield rz, qz, wz
            else:
                stack.append((j, rz, qz, wz))


def grammar_future(z, state, horizon):
    q, T, w = state, 0, ""
    while T < horizon:
        if z % 2 == 0:
            z = 3 * z // 2
            q = min(2, q + 1)
            w += "O"
        else:
            if q < 2:
                return T, w, True
            z = (z + 1) // 2
            q = 0
            w += "E"
        T += 1
    return T, w, False


def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def grammar_haar(T):
    h = [Fraction(1)] * 3
    for _ in range(T):
        h = [h[1] / 2, h[2] / 2, (h[2] + h[0]) / 2]
    return h


def grammar_band(b):
    lo, hi = 1 << b, 1 << (b + 1)
    K = threshold(lo)
    candidates = {}
    W = 0
    for z, q, w in grammar_words(K):
        W += 1
        if lo <= z < hi:
            require(z not in candidates, "canonical past has multiplicity one")
            require(canonical_past(z, K)[:2] == (w, q), "independent canonical inverse")
            candidates[z] = (q, w)
    require(W == fibonacci(K + 2), "Fibonacci exact word count")
    if b <= 12:
        brute = {z for z in range(lo, hi) if canonical_past(z, K) is not None}
        require(set(candidates) == brute, "independent exhaustive band cover")
    histogram, states = Counter(), Counter()
    hits, longest = [], None
    for z, (q, w) in candidates.items():
        T, fw, exited = grammar_future(z, q, b + 1)
        histogram[T] += 1
        states[q] += 1
        if T >= b + 1:
            hits.append(dict(z=z, state=q, past=w, future=fw))
        if longest is None or T > longest["time"]:
            longest = dict(z=z, state=q, time=T, past=w, future=fw, exited=exited)
    print(json.dumps(dict(grammar="no EE or EOE", b=b, K=K,
                          formal_words=W, past_count=len(candidates),
                          state_counts=dict(states), future_histogram=dict(sorted(histogram.items())),
                          full_joint_count=len(hits), full_hits=hits[:10], longest=longest)), flush=True)


def grammar_profiles(records):
    rows = []
    for rec in records:
        K = rec["K"]
        histogram = {int(t): n for t, n in rec["future_histogram"].items()}
        weights = [fibonacci(K), fibonacci(K - 1), fibonacci(K)]
        ratios = []
        for T in range(1, rec["b"] + 2):
            mass = sum(n for t, n in histogram.items() if t >= T)
            reference = sum(n * p for n, p in zip(weights, grammar_haar(T)))
            ratios.append((Fraction(mass) / reference, T, mass, reference))
        ratio, T, mass, reference = max(ratios)
        rows.append(dict(b=rec["b"], ratio=str(ratio), T=T, mass=mass,
                         reference=str(reference),
                         selected_phase=20 * 3**K < 21 * 2**(rec["b"] + 1)))
    z = 1778076927
    w, q, root = canonical_past(z, 20)
    T, fw, exited = grammar_future(z, q, 200)
    require(T == 31 and exited, "full finite joint witness ends at its first violation")
    print(json.dumps(dict(profiles=rows, full_joint_witness=dict(z=z, root=root,
                          K=20, b=30, state=q, past=w, future=fw,
                          future_time=T, initial_odd_run_may_be_partial=True))), flush=True)


def compositions(O, length):
    coefficients = {0: 1}
    for _ in range(length):
        nxt = Counter()
        for s, count in coefficients.items():
            for d in (1, 2, 3):
                nxt[s + d] += count
        coefficients = nxt
    return coefficients.get(O, 0)


def pressure():
    L, O, blocks = 68, 43, 25
    m = compositions(O, blocks)
    require(m == 19331110150, "exact alphabet cardinality")
    require(2**L < 3**O < 2**(L + 1), "all returns have slope between one and two")
    # Rigorous rational lower bound for the joint word/Haar exponent.
    # log_2(m)>854/25 and log_2(3^43)<341/5.
    require(m**25 > 2**854, "word entropy lower bound")
    require(3**215 < 2**341, "slope logarithm upper bound")
    lower = Fraction(854, 25) / Fraction(341, 5) + Fraction(854, 25) / 68 - 1
    require(lower > 0, "strictly supercritical joint exponent")
    # The broader min-run-two language has a small but rigorously negative exponent.
    # phi < 16181/10000 and theta < 14656/10000;
    # these elementary root bounds can be checked by polynomial signs.
    phi_hi, theta_hi = Fraction(16181, 10000), Fraction(14656, 10000)
    require(phi_hi**2 - phi_hi - 1 > 0, "golden ratio upper bracket")
    require(theta_hi**3 - theta_hi**2 - 1 > 0, "grammar growth root upper bracket")
    # phi < 3^(439/1000), theta < 2^(552/1000), sum 0.991 < 1.
    require(phi_hi**1000 < 3**439, "past entropy rational bound")
    require(theta_hi**1000 < 2**552, "future entropy rational bound")

    # Four literal return words from the fixed alphabet, one common integer root.
    u = (1,) * 16 + (3,) * 9
    v = tuple(reversed(u))
    a = tuple([2] * 18 + [1] * 7)
    w = u + v + a + tuple(reversed(a))
    for block in (u, v, a, tuple(reversed(a))):
        require(len(block) == blocks and sum(block) == O,
                "same fixed return alphabet")
    T, oo, E = data(w)
    modulus = 1 << (T + 3)
    z = ((1 << (T + 2)) - E) * pow(3**oo, -1, modulus) % modulus
    initial = z
    tape, anchors = [], []
    for d in w:
        require(v2(z) == d, "literal maximal odd-run depth")
        anchors.append((len(tape), d))
        tape.extend(range(d, 0, -1))
        tape.append(0)
        z = (3**d * z + (1 << d)) >> (d + 1)
    require(v2(z) == 2, "literal terminal depth")
    tape.append(2)
    cones = 0
    for t, d in anchors:
        if d >= 2:
            require(all(3 * tape[s] - 2 * (s - t) <= 3 * d
                        for s in range(t, len(tape))), "bounded-depth pd cone")
            cones += 1
    # Test the finite Haar formula independently by every dyadic residue.
    haar_checks = 0
    for T0 in range(1, 13):
        h = grammar_haar(T0)
        for q in range(3):
            count = sum(grammar_future(z0, q, T0)[0] == T0 for z0 in range(1 << T0))
            require(Fraction(count, 1 << T0) == h[q], "independent exact Haar count")
            haar_checks += 1
    canonical_checks = 0
    for K in range(2, 21):
        states, residues = Counter(), set()
        for rz, qz, wz in grammar_words(K):
            states[qz] += 1
            require(rz not in residues, "global canonical residue injection")
            residues.add(rz)
            tt, oo0, aa = shortcut_data(wz)
            require(rz == aa * pow(1 << tt, -1, 3**K) % 3**K,
                    "independent affine residue")
            if rz:
                require(canonical_past(rz, K)[:2] == (wz, qz), "global canonical inverse")
            canonical_checks += 1
        require([states[q] for q in range(3)] ==
                [fibonacci(K), fibonacci(K - 1), fibonacci(K)], "exact three-state word counts")
    print(json.dumps(dict(fixed_alphabet=dict(time=L, odd_count=O, even_count=blocks,
                            cardinality=m, exponent_lower_bound=str(lower)),
                          min_run_two_exponent_upper_bound="-9/1000",
                          fixed_root=initial, root_bits=initial.bit_length(),
                          literal_return_words=4, literal_depth_blocks=len(w),
                          time=T, odd_count=oo, pd_cones_checked=cones,
                          endpoint=z, haar_checks=haar_checks, canonical_checks=canonical_checks,
                          ordinary_infinite_realizer_claimed=False)), flush=True)


def broader_future(z, horizon):
    """Start just after an E; accept all depths >=2, keeping actual time."""
    T, depths = 0, []
    while T < horizon:
        d = v2(z) if z else 0
        if d < 2:
            return dict(time=T + d, depth_word=depths, next_depth=d, exited=True)
        if T + d >= horizon:
            return dict(time=horizon, depth_word=depths, next_depth=d, exited=False)
        z = (3**d * z + (1 << d)) >> (d + 1)
        T += d + 1
        depths.append(d)
    return dict(time=T, depth_word=depths, next_depth=None, exited=False)


def fixtures():
    rows = []
    for a in (40806, 1778076):
        k = 3 * a + 2
        z = 7 * (3**k - 1) // 22
        fut = broader_future(z, z.bit_length())
        rows.append(dict(label="exact_power", a=a, k=k, bits=z.bit_length(), **fut))
    assets = ROOT / Path("wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/terminal_bank/evidence/assets")
    for name in ("weak_fake.json", "strong_fake.json"):
        rec = json.loads((assets / name).read_text())
        U = int(rec["U_hex"], 16)
        z = 7 * (U - 1) // 22
        # An explicit short inverse check is enough to disqualify both
        # nonpowers as joint-past counterexamples; no large census is run.
        K = threshold(z)
        past_record = canonical_past(z, K)
        require(past_record is None, "retained nonpower lacks the required grammar past")
        rows.append(dict(label=name, bits=z.bit_length(), K=K, canonical_past_exists=False))
    for u, n, C in (((2, 3), 58, 68), ((2, 3), 59, 76),
                     ((2, 2, 3), 151, 268), ((2, 2, 3), 149, 352),
                     ((2, 3, 3), 33, 2512), ((2, 3, 3), 37, 2044)):
        t, o, E = data(u)
        Q = 3**o - (1 << t)
        root, rem1 = divmod(C * (1 << (n * t)) - E, Q)
        z, rem2 = divmod(C * 3**(n * o) - E, Q)
        require(rem1 == rem2 == 0 and root > 0, "fixed periodic-past pair")
        actual = root
        for d in u * n:
            require(v2(actual) == d, "literal periodic past")
            actual = (3**d * actual + (1 << d)) >> (d + 1)
        require(actual == z, "same endpoint after the whole past")
        rows.append(dict(label="periodic", u=u, n=n, C=C, t=t, o=o,
                         endpoint=z, **broader_future(z, z.bit_length())))
    controls = []
    for base, sign, x, ds in ((3, -1, 5, (2, 2, 2)),
                               (5, 1, 4914589, (3, 3, 2, 2, 2, 3))):
        z = (base - 2) * x + sign
        z0 = z
        w = "".join("O" * d + "E" for d in ds)
        require("EE" not in w and "EOE" not in w, "control grammar")
        for symbol in w:
            if symbol == "O":
                require(x % 2 == 1 and z % 2 == 0, "literal odd step")
                x = (base * x + sign) // 2
                z = base * z // 2
            else:
                require(x % 2 == 0 and z % 2 == 1, "literal even step")
                x //= 2
                z = (z + sign) // 2
            require(z == (base - 2) * x + sign, "same positive ordinary control orbit")
        T, O, A = shortcut_data(w, base, sign)
        require((1 << T) * z == base**O * z0 + A, "control exact affine identity")
        controls.append(dict(base=base, sign=sign, initial_z=z0, end_z=z, word=w))
    print(json.dumps(dict(fixtures=rows, controls=controls)), flush=True)
