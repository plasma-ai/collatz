"""Exact battery for the endpoint-height reach law of completion-reading.

Stdlib only, exact integers, no floating point and no logarithm call: every
dyadic-scale decision is an integer power comparison.  Every printed claim is
exit-determining -- the script exits nonzero if any check fails.

Checked, at the recorded rungs (19,12) and (27,17) of the transport spine:

  1. Endpoint forcing.  A word reads a v-zero-run closer at inverse endpoint h
     only if its 2-adic seed has bit h set; hence height(seed) >= h.
  2. The height collar.  For a fixed base the endpoint map t -> h = tau - t
     (mod P) is a bijection, so the offsets a height-l word can read form a
     single one-sided interval of exactly l+1 offsets anchored at the base's
     own phase tau.
  3. Reach.  Counts of readable v-bad chain heads at each height, at both
     rungs, including the rung's own dyadic scale.
  4. Incomparability.  The height budget is not the lift collar reparameterised:
     exact witnesses whose lift order and height order disagree.
  5. Forced/free dichotomy.  Occurrences whose tape window lies inside the rung
     residue block are read or not according to the residue -- across every
     carry class -- while occurrences whose window lies above it are free.
  6. Zone census.  For every phase of the coset, the zone status of the
     height-l read interval against the dlog-anchor Zone I/Zone II boundary.
  7. The read-set/window-minimum identity in its CORRECT boundary form:
     the readable closers of a height-l word are the v-bad states among
     B_v..B_l (endpoints h in [v, l] only -- a window ending at h < v is
     not well formed), and the read set is nonempty iff the ODD-restricted
     window minimum min{B_h : v <= h <= l, B_h odd} < D/2^v.  The
     unrestricted minimum m(W) < D/2^v is necessary only: at (19,12),
     hover base, l = 14 the window minimum is 94 < 111 yet nothing is
     readable (the sub-threshold dip is even), and base 105 carries the
     v-bad state 105 at h = 0 < v where no well-formed window exists.
     Both counterexample cells are pinned, plus a tight-threshold cell
     (base 4672 = 73*2^6, odd-minimum 73) that any threshold mutation
     must kill.
"""

import argparse
import json
import os
import sys

CHECKS = []
FAILED = []

SPINE = [(3, 2), (5, 3), (8, 5), (19, 12), (27, 17)]


def check(name, got, want):
    ok = got == want
    CHECKS.append({"name": name, "ok": ok, "got": repr(got), "want": repr(want)})
    if not ok:
        FAILED.append(name)
    print(f"[{'ok ' if ok else 'FAIL'}] {name}: got={got!r} want={want!r}")


def record(name, value):
    CHECKS.append({"name": name, "ok": True, "got": repr(value), "want": None})
    print(f"[--- ] {name}: {value!r}")


def conductor(A, K):
    return abs(2 ** A - 3 ** K)


def order_mod(base, m):
    x, n = base % m, 1
    while x != 1:
        x = (x * base) % m
        n += 1
    return n


def coset_table(a, D, P):
    tab, x = {}, a % D
    for t in range(P):
        tab.setdefault(x, t)
        x = (2 * x) % D
    return tab


def ceil_log2(n):
    """ceil(log2 n) by integer bit length; no floating point."""
    return (n - 1).bit_length()


def base_of_seed(N, A, D):
    R = N % 2 ** A
    X = (D * R) % 2 ** A
    return (-X) % D, R, X


def heads(v, D, cos):
    out = []
    for y in range(1, D, 2):
        if (2 ** v) * y >= D:
            break
        t = cos.get(y)
        if t is not None:
            out.append((y, t))
    out.sort(key=lambda p: p[1])
    return out


def endpoint(tau, t, P):
    return (tau - t) % P


def read_score(N, tau, t, v, P):
    """Hamming defect of the seed tape against the closer word 0^v 1."""
    h = endpoint(tau, t, P)
    L = v + 1
    if h < L - 1:
        return None, h
    blk = [(N >> (h - L + 1 + i)) & 1 for i in range(L)]
    xi = [0] * v + [1]
    return sum(1 for x, z in zip(blk, xi) if x != z), h


def anchor_lattice(D, K, cos, k):
    """dlogs of the licensed units eta q 3^gamma lying in the coset."""
    Q = {1}
    for i in range(1, k):
        d = conductor(*SPINE[i])
        if d > 1:
            Q.add(d)
    for i in range(1, k + 1):
        d = abs(2 ** (SPINE[i][0] - SPINE[i - 1][0])
                - 3 ** (SPINE[i][1] - SPINE[i - 1][1]))
        if d > 1:
            Q.add(d)
    lam, labels = set(), []
    for q in sorted(Q):
        for g in range(K):
            for eta in (1, -1):
                w = eta * q * pow(3, g)
                if (w % D) in cos:
                    lam.add(cos[w % D])
                    labels.append(w)
    return Q, lam, labels


def rung(A, K, kprev):
    D, Dp = conductor(A, K), conductor(*SPINE[kprev])
    P = order_mod(2, D)
    a = pow(Dp, -1, D)
    return D, Dp, P, a, coset_table(a, D, P)


# ----------------------------------------------------------------- base rung

def base_rung(v=6):
    print("== base rung (19,12) ==")
    k = SPINE.index((19, 12))
    A, K = 19, 12
    D, Dp, P, a, cos = rung(A, K, k - 1)
    check("D", D, 7153)
    check("D_p", Dp, 13)
    check("P = ord_D(2)", P, 1705)
    check("a = D_p^{-1}", a, 2201)
    cat = heads(v, D, cos)
    check("v=6 closers in the plus hover coset", len(cat), 14)

    # the carry classes of the plus-hover base: X = cD - b in [0, 2^A)
    b = a
    residues = []
    c = 1
    while c * D - b < 2 ** A:
        residues.append((c, ((c * D - b) * pow(D, -1, 2 ** A)) % 2 ** A))
        c += 1
    check("carry classes", len(residues), 73)
    check("carry residues are a run of consecutive integers",
          [R for (_, R) in residues],
          list(range(residues[0][1], residues[0][1] + len(residues))))
    tau = cos[b]
    check("tau of the plus-hover base", tau, 0)

    hs = {t: endpoint(tau, t, P) for (y, t) in cat}
    record("closer endpoints h(t)", hs)
    check("no cataloged endpoint sits below v at this base "
          "(the h >= v readability clip is vacuous here)",
          min(hs.values()) >= 6, True)

    # 1. endpoint forcing: score 0 forces bit h of the seed, so clearing bit h
    # must break every read.  Tested against seeds that otherwise read.
    viol = 0
    for (y, t) in cat:
        h = hs[t]
        for junk in (0, 1, 2 ** 5 - 1, 2 ** (h + 3) if h > 0 else 0):
            N = (residues[0][1] | junk | (1 << h))
            for j in range(max(h - v, 0), h):
                N &= ~(1 << j)
            if read_score(N, tau, t, v, P)[0] != 0:
                continue                      # not a reading seed; skip
            if read_score(N & ~(1 << h), tau, t, v, P)[0] == 0:
                viol += 1                     # read survived clearing bit h
    check("clearing tape bit h destroys every read at endpoint h", viol, 0)

    # 2. the height collar is one interval of exactly l+1 offsets
    for ell in (0, 1, A, 2 * A, 100, 1444, 1616, P - 1):
        S = {t for t in range(P) if endpoint(tau, t, P) <= ell}
        I = {(tau - j) % P for j in range(ell + 1)}
        check(f"height-{ell} read set is one interval of {min(ell+1, P)} "
              f"offsets", (len(S), S == I), (min(ell + 1, P), True))

    # 3. reach
    reach = {ell: sum(1 for (y, t) in cat if hs[t] <= ell)
             for ell in (A, 2 * A, 100, 500, 1000, 1444, 1616, P - 1)}
    record("closers reachable at height l", reach)
    check("at the rung's own dyadic scale only one closer is reachable",
          reach[A], 1)
    check("the full catalogue needs height 1616", reach[1616], 14)

    # 4. incomparability with the lift budget
    Q, lam, labels = anchor_lattice(D, K, cos, k)
    check("Q_k", sorted(Q), [1, 5, 13, 139])
    check("licensed labels", len(labels), 36)
    check("anchor-lattice offsets", len(lam), 36)
    rho = ceil_log2(D * Dp)
    check("rho = ceil(log2(D D_p))", rho, 17)
    check("integer-power bracket for rho",
          2 ** (rho - 1) < D * Dp <= 2 ** rho, True)
    Dpinv = pow(Dp, -1, D)
    lift = {}
    for (y, t) in cat:
        best = None
        for w in labels:
            x, m = (w * Dpinv) % D, None
            for mm in range(P):
                if x == y:
                    m = mm
                    break
                x = (2 * x) % D
            if m is None:
                continue
            u = w * 2 ** m
            yy = (u * Dpinv) % D
            s = (Dp * yy - u) // D
            l2 = (s - s % Dp) // Dp
            if best is None or abs(l2) < best:
                best = abs(l2)
        lift[t] = best.bit_length()
    pair = {t: (lift[t], hs[t]) for (y, t) in cat}
    record("per-closer (min lift bits, min height)", pair)
    check("25@261 costs 21 lift bits and height 1444", pair[261], (21, 1444))
    check("47@1690 costs 29 lift bits and height 15", pair[1690], (29, 15))
    check("the two orders disagree, so neither budget dominates",
          pair[261][0] < pair[1690][0] and pair[261][1] > pair[1690][1], True)

    # 5. forced / free dichotomy
    shallow = [t for (y, t) in cat if hs[t] < A]
    check("exactly one closer has its window inside the residue block",
          len(shallow), 1)
    check("every carry class reads it",
          sum(1 for (_, R) in residues
              if read_score(R, tau, shallow[0], v, P)[0] == 0), len(residues))
    check("every other closer has h >= A + v",
          all(hs[t] >= A + v for (y, t) in cat if hs[t] >= A), True)
    R0 = residues[0][1]

    def realise(target):
        N = R0
        for t in target:
            N |= 1 << hs[t]
            for j in range(hs[t] - v, hs[t]):
                N &= ~(1 << j)
        return N

    free = [t for (y, t) in cat if hs[t] >= A]
    for target in ([], [261], [261, 779, 973], [89], free):
        N = realise(target)
        got = sorted(t for (y, t) in cat if read_score(N, tau, t, v, P)[0] == 0)
        check(f"realised read set for {target}",
              got, sorted(set(target) | {shallow[0]}))
        check(f"base preserved for {target}", base_of_seed(N, A, D)[0], b)
    check("free closers", len(free), 13)

    # 6. zone census of the height-l read interval, over every phase
    zoneI = {(o + d) % P for o in lam for d in range(-rho, rho + 1)}
    check("cyclic Zone I", len(zoneI), 957)
    collar = {(o + m) % P for o in lam for m in range(rho + 1)}
    check("forward collar", len(collar), 549)
    census = {}
    for ell in (A, A + 8, 40, 100):
        wholly_i = wholly_ii = mixed = 0
        for t0 in range(P):
            I = {(t0 - j) % P for j in range(ell + 1)}
            if I <= zoneI:
                wholly_i += 1
            elif not (I & zoneI):
                wholly_ii += 1
            else:
                mixed += 1
        census[ell] = (wholly_i, wholly_ii, mixed)
    record("phases whose height-l read interval is (Zone I only, Zone II only,"
           " mixed)", census)
    check("at the rung's own scale a positive fraction of phases read Zone II "
          "only", census[A][1], 356)
    check("at the rung's own scale the census partitions the period",
          sum(census[A]), P)
    check("every closer has endpoint <= A for exactly A+1 phases",
          sorted({sum(1 for t0 in range(P) if (t0 - t) % P <= A)
                  for (y, t) in cat}), [A + 1])
    check("and is READABLE (v <= h <= A) for exactly A+1-v of them",
          sorted({sum(1 for t0 in range(P) if 6 <= (t0 - t) % P <= A)
                  for (y, t) in cat}), [A + 1 - 6])
    check("F7 control: the truncated 79/50 surrogate reverses the (19,12) "
          "corner sign decided by integers",
          (3 ** 12 > 2 ** 19, 12 * 79 < 19 * 50), (True, True))

    # the recorded four Zone-II witnesses sit outside the budget collar
    Z = {261, 779, 973, 1690}
    check("the four recorded Zone-II witnesses are closers", Z <= set(hs), True)
    check("they are disjoint from the anchor lattice", len(Z & lam), 0)
    check("disjoint from cyclic Zone I", len(Z & zoneI), 0)
    check("disjoint from the forward collar at radius rho", len(Z & collar), 0)
    smallest = next(Rr for Rr in range(P)
                    if Z <= {(o + m) % P for o in lam for m in range(Rr + 1)})
    check("smallest forward-collar radius containing them", smallest, 28)


# --------------------------------------------------------------- deeper rung

def deep_rung(v=6):
    print("\n== deeper rung (27,17) ==")
    k = SPINE.index((27, 17))
    A, K = 27, 17
    D, Dp, P, a, cos = rung(A, K, k - 1)
    check("D", D, 5077565)
    check("D_p", Dp, 7153)
    check("P = ord_D(2)", P, 1001140)
    rho = ceil_log2(D * Dp)
    check("rho", rho, 36)
    check("integer-power bracket for rho",
          2 ** (rho - 1) < D * Dp <= 2 ** rho, True)
    cat = heads(v, D, cos)
    record("v=6 closers in the plus hover coset", len(cat))
    b = a
    X = D - b
    R0 = (X * pow(D, -1, 2 ** A)) % 2 ** A
    check("carry-1 residue carries the plus-hover base",
          base_of_seed(R0, A, D)[0], b)
    tau = cos[b]
    check("no cataloged endpoint sits below v at this base",
          min(endpoint(tau, t, P) for (y, t) in cat) >= 6, True)
    reach = {ell: sum(1 for (y, t) in cat if endpoint(tau, t, P) <= ell)
             for ell in (A, 2 * A, 1000, 10 ** 5, P - 1)}
    record("closers reachable at height l", reach)
    check("at the rung's own dyadic scale nothing is reachable", reach[A], 0)
    check("the whole catalogue is reached only at height P-1",
          reach[P - 1], len(cat))
    for ell in (A, 2 * A, 1000):
        S = {t for t in range(P) if endpoint(tau, t, P) <= ell}
        check(f"height-{ell} read set is one interval of {ell+1} offsets",
              len(S), ell + 1)
    deep = max(cat, key=lambda p: endpoint(tau, p[1], P))
    h = endpoint(tau, deep[1], P)
    N = R0 | (1 << h)
    for j in range(h - v, h):
        N &= ~(1 << j)
    s, hh = read_score(N, tau, deep[1], v, P)
    check(f"the deepest closer y={deep[0]}@{deep[1]} is read by a height-{h} "
          f"word", (s, hh), (0, h))
    check("and by nothing shorter: its endpoint exceeds the rung scale",
          h > A, True)
    check("base preserved", base_of_seed(N, A, D)[0], b)
    record("deepest endpoint against the period", (h, P - 1))


def dict_states(b, D, n):
    out, B = [], b
    for _ in range(n):
        out.append(B)
        B = (B + (B & 1) * D) // 2
    return out


def window_identity(v=6):
    """The height-l read set IS the v-bad set of the initial window, in the
    correct boundary form: endpoints h in [v, l] only, and nonemptiness is
    decided by the ODD-restricted window minimum."""
    print("\n== the read set is a windowed-minimum statistic ==")
    for (A, K, kprev, base0, ells) in [
            (19, 12, 2, None, (14, 15, 19, 100, 1444, 1616)),
            (19, 12, 2, 105, (0, 5, 10, 19)),
            (19, 12, 2, 4672, (6, 12)),
            (27, 17, 3, None, (27, 1000, 10 ** 5))]:
        D, Dp, P, a, cos = rung(A, K, kprev)
        base = a if base0 is None else base0
        tau = cos[base]
        cat = {t: y for y in range(1, D, 2)
               if (2 ** v) * y < D and (t := cos.get(y)) is not None}
        S = dict_states(base, D, max(ells) + 1)
        thr = D // 2 ** v
        for ell in ells:
            # readable closers: catalog route with the h >= v clip
            side1 = sorted(t for t in cat if v <= (tau - t) % P <= ell)
            # v-bad states among B_v..B_ell: the state route
            side2 = sorted((tau - h) % P for h in range(v, ell + 1)
                           if S[h] & 1 and (2 ** v) * S[h] < D)
            check(f"({A},{K}) base {base} l={ell}: readable set == v-bad "
                  f"states of B_v..B_l", (len(side1), side1 == side2),
                  (len(side2), True))
            odds = [S[h] for h in range(v, ell + 1) if S[h] & 1]
            m_odd = min(odds) if odds else D
            check(f"({A},{K}) base {base} l={ell}: nonempty iff "
                  f"odd-restricted min < D/2^v",
                  len(side1) > 0, m_odd < thr)
            if side1:
                check(f"({A},{K}) base {base} l={ell}: the unrestricted "
                      f"minimum is necessary", min(S[:ell + 1]) < thr, True)
            if len(side1) >= 4:
                check(f"({A},{K}) base {base} l={ell}: count within a "
                      f"factor 2 of l*|catalogue|/P",
                      (2 * ell * len(cat) >= len(side1) * P
                       and 2 * len(side1) * P >= ell * len(cat)), True)
        record(f"({A},{K}) base {base} window minima (unrestricted, "
               f"odd-restricted over [v,l])",
               {ell: (min(S[:ell + 1]),
                      min([S[h] for h in range(v, ell + 1) if S[h] & 1],
                          default=D)) for ell in ells})
        record(f"({A},{K}) threshold D/2^v", thr)
    # the two boundary counterexamples and the tight cell, pinned exactly
    D, Dp, P, a, cos = rung(19, 12, 2)
    cat = {t: y for y in range(1, D, 2)
           if (2 ** v) * y < D and (t := cos.get(y)) is not None}
    S = dict_states(a, D, 16)
    check("boundary counterexample (even dip): (19,12) hover l=14: window "
          "minimum below the threshold yet NOTHING readable",
          (min(S[:15]), min(S[:15]) < D // 2 ** v,
           sorted(t for t in cat if v <= (0 - t) % P <= 14)),
          (94, True, []))
    S2 = dict_states(105, D, 11)
    check("boundary counterexample (head clip): base 105 carries the v-bad "
          "state 105 at h=0 < v (unreadable); first readable endpoint h=10",
          (S2[0], cos[105],
           [h for h in range(0, v) if S2[h] & 1 and (2 ** v) * S2[h] < D],
           [h for h in range(v, 11) if S2[h] & 1 and (2 ** v) * S2[h] < D]),
          (105, 1675, [0], [10]))
    S3 = dict_states(4672, D, 13)
    check("tight cell: base 4672 = 73*2^6 has odd-restricted minimum 73 "
          "in (thr/2, thr) at l in {6, 12}",
          (S3[6], 2 * 73 > D // 2 ** v, 73 < D // 2 ** v), (73, True, True))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--output-dir", default=None)
    args = ap.parse_args()
    base_rung()
    deep_rung()
    window_identity()
    status = "PASS" if not FAILED else "FAIL"
    print(f"\nENDPOINT-HEIGHT REACH: {status} checks={len(CHECKS)} "
          f"failed={FAILED if FAILED else 'none'}")
    if args.output_dir:
        os.makedirs(args.output_dir, exist_ok=True)
        with open(os.path.join(args.output_dir, "certificate.json"), "w") as fh:
            json.dump({"status": status, "checks": CHECKS, "failed": FAILED},
                      fh, indent=1)
    return 1 if FAILED else 0


if __name__ == "__main__":
    sys.exit(main())
