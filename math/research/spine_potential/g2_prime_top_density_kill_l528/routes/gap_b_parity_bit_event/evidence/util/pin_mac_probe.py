#!/usr/bin/env python3
"""Independent probe of the (T10) repetition-price pin and the MAC-r/REP core.

Fifth code path over the (T10)/(T12) composite, with mechanisms disjoint
from the other filed drivers:
- blocks read off literal Terras orbits by parity runs (no parity-string
  simulation, no 2-adic lifting, no modular-inverse carry);
- the MAC-r chain extracted by VALUATIONS ONLY (a_i from v2(Y_i), z_i the
  odd part; cross-checked against the observed depth-1 anchor counts, and
  the corner return-exponent lemma's exit arm checked structurally);
- (T10) pattern maps built by exact Fraction affine COMPOSITION, the pin
  checked with its +2 sharpening on repeats found by scanning real orbit
  block words (tightness: minimum slack exactly 2 over the scan).

Exit 0 iff every check passes and the mutation tooth fires.
"""
import sys
from fractions import Fraction


def T(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


def T_twin(x):
    return (3 * x - 1) // 2 if x & 1 else x // 2


def v2(n):
    n = abs(n)
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def v3(n):
    n = abs(n)
    v = 0
    while n % 3 == 0:
        n //= 3
        v += 1
    return v


def blocks_of(x, nblocks, step=T):
    """Decompose the orbit of odd x into nblocks (d,g) blocks; also return
    the odd anchor value at the start of each block."""
    assert x & 1
    out, anchors = [], []
    cur = x
    for _ in range(nblocks):
        anchors.append(cur)
        d = 0
        while cur & 1:
            cur = step(cur)
            d += 1
        g = 0
        while cur > 1 and not (cur & 1):
            cur = step(cur)
            g += 1
        if cur <= 1 and not (cur & 1):
            break
        out.append((d, g))
        if cur == 1 and step is T:
            # continue through the trivial cycle 1 -> 2 -> 1 as blocks (1,1)
            pass
    return out[: len(anchors)], anchors[: len(out)]


def affine_of_pattern(P, twin=False):
    """Exact affine map U -> A*U + c for the block pattern P."""
    A, c = Fraction(1), Fraction(0)
    for (d, g) in P:
        # d odd steps: U -> (3/2)^d U ; g even steps: U -> U/2 + s per step
        s = Fraction(-1) if twin else Fraction(1)
        A1 = Fraction(3, 2) ** d
        A2 = Fraction(1, 2 ** g)
        c2 = s * (2 - Fraction(2, 2 ** g))  # sum_{k<g} s/2^k = s(2 - 2^{1-g})
        A, c = A1 * A2 * A, A2 * (A1 * c) + c2
    return A, c


CHECKS = 0


def ck(cond, msg):
    global CHECKS
    if not cond:
        print(f"FAIL: {msg}")
        sys.exit(1)
    CHECKS += 1


def main():
    # ---- leg 0: U block law on literal orbits --------------------------
    for x in range(3, 4001, 2):
        blks, anchs = blocks_of(x, 40)
        U = 2 * (x + 1)
        cur = x
        for (d, g), a in zip(blks, anchs):
            ck(2 * (a + 1) == U, f"U anchor mismatch at x={x}")
            for _ in range(d):
                ck(cur & 1, f"parity d x={x}")
                cur = T(cur)
            for _ in range(g):
                ck(not (cur & 1), f"parity g x={x}")
                cur = T(cur)
            Uf = Fraction(3 ** d, 2 ** (d + g)) * U + (2 - Fraction(2, 2 ** g))
            ck(Uf == 2 * (cur + 1), f"U block law x={x} block ({d},{g})")
            U = 2 * (cur + 1)

    # ---- leg 1: (T10) pattern algebra + pin on real repeats ------------
    pins = 0
    min_slack = None
    for x in range(3, 20001, 2):
        blks, anchs = blocks_of(x, 60)
        n = len(blks)
        for plen in (1, 2, 3):
            for j in range(0, n - 2 * plen):
                P = tuple(blks[j : j + plen])
                # count consecutive repeats of P after position j
                h = 0
                while j + (h + 1) * plen + plen <= n and tuple(
                    blks[j + (h + 1) * plen : j + (h + 2) * plen]
                ) == P:
                    h += 1
                if h < 1:
                    continue
                hh = h + 1  # total consecutive applications of P from anchor j
                NP = sum(d + g for d, g in P)
                DP = sum(d for d, g in P)
                A, c = affine_of_pattern(P)
                ck(A == Fraction(3 ** DP, 2 ** NP), f"ratio x={x} P={P}")
                QP = 2 ** NP - 3 ** DP
                MP = c * 2 ** NP
                ck(MP.denominator == 1, f"M not integer P={P}")
                MP = int(MP)
                ck(QP % 2 == 1, f"Q even P={P}")
                Uj = 2 * (anchs[j] + 1)
                pin = Uj * QP - MP
                if pin == 0:
                    continue  # escape branch: literal cycle
                ck(v2(pin) >= hh * NP, f"PIN x={x} P={P} hh={hh} v2={v2(pin)} < {hh*NP}")
                # RESOLVE addendum: the transported pin carries +2 always
                ck(v2(pin) >= hh * NP + 2,
                   f"PIN+2 x={x} P={P} hh={hh} v2={v2(pin)} < {hh*NP+2}")
                ck(abs(pin) >= 2 ** (hh * NP), f"SIZE x={x} P={P} hh={hh}")
                slack = v2(pin) - hh * NP
                min_slack = slack if min_slack is None else min(min_slack, slack)
                pins += 1
    ck(pins > 500, f"too few pin instances: {pins}")
    # RESOLVE's +2 sharpening is tight: minimum observed slack exactly 2
    ck(min_slack == 2, f"min pin slack {min_slack} != 2 (RESOLVE addendum)")

    # ---- leg 2: MAC-r by valuations + REP + BURST core on X(K) ---------
    mac_steps = 0
    max_h = 0
    for K in range(4, 31):
        X = 2 ** (3 * K + 7) - 5
        blks, anchs = blocks_of(X, 3 * K + 40)
        # maximal corner-confined prefix: d in {1,2}, g == 1
        m = 0
        while m < len(blks) and blks[m][0] in (1, 2) and blks[m][1] == 1:
            m += 1
        d2 = [i for i in range(m) if blks[i][0] == 2]
        Ys, As, Zs = [], [], []
        for k, i in enumerate(d2):
            Y = (3 * anchs[i] - 1) // 2
            w = v2(Y)
            if w % 2 == 0:
                # odd q: the forcing lemma's exit arm — the return never
                # completes, so this must be the LAST depth-2 anchor in the
                # corner-confined prefix.
                ck(k == len(d2) - 1, f"odd-q anchor not last K={K}")
                Ys.append(Y)
                As.append(None)
                Zs.append(None)
                continue
            a = (w + 1) // 2
            z = Y // 2 ** w
            Ys.append(Y)
            As.append(a)
            Zs.append(z)
        for t in range(len(d2) - 1):
            if As[t] is None or As[t + 1] is None:
                continue
            i, i2 = d2[t], d2[t + 1]
            # a_t - 2 must equal the observed depth-1 anchors between them
            ck(As[t] - 2 == i2 - i - 1, f"r-count K={K} t={t}")
            ck(Ys[t + 1] == 3 ** As[t] * Zs[t] + 1, f"MAC-r K={K} t={t}")
            ck(v3(Ys[t + 1] - 1) == As[t], f"v3 K={K} t={t}")
            mac_steps += 1
        # a=2 runs (h = number of 2->2 edges, run start needs next MAC step)
        t = 0
        while t < len(d2) - 1:
            if As[t] == 2 and As[t] is not None:
                h = 0
                while t + h + 1 < len(d2) and As[t + h + 1] == 2 and d2[t + h + 1] == d2[t + h] + 1:
                    h += 1
                if h >= 1:
                    zj, zjh = Zs[t], Zs[t + h]
                    ck(8 ** h * (zjh + 1) == 9 ** h * (zj + 1), f"REP tel K={K}")
                    ck((zj + 1) % 8 ** h == 0, f"REP div K={K}")
                    ck(zj + 1 >= 8 ** h, f"REP size K={K}")
                    Yj = Ys[t]
                    ck(Yj == 8 * zj, f"runstart K={K}")
                    ck(2 ** (3 * (h + 1)) <= Yj + 8 <= 2 * Yj, f"BURST core K={K} h={h}")
                    max_h = max(max_h, h)
                t += h + 1
            else:
                t += 1
    ck(mac_steps > 200, f"too few MAC steps: {mac_steps}")
    ck(max_h >= 20, f"max run h={max_h} too small to stress REP")

    # ---- leg 3: twin escape branch --------------------------------------
    A, c = affine_of_pattern(((2, 1),), twin=True)
    ck(A == Fraction(9, 8) and c == -1, "twin (2,1) affine")
    Ustar = c / (1 - A)
    ck(Ustar == 8, f"twin U* {Ustar}")
    # realized twin cycle 5 -> 7 -> 10 -> 5 with U^-(5) = 2*(5-1) = 8 = U*
    x = 5
    seq = [x]
    for _ in range(3):
        x = T_twin(x)
        seq.append(x)
    ck(seq == [5, 7, 10, 5], f"twin cycle {seq}")
    ck(2 * (5 - 1) == 8, "twin U^- anchor")
    # plus-lane (2,1): U* negative (supercritical pattern), unreachable
    Ap, cp = affine_of_pattern(((2, 1),))
    ck(cp / (1 - Ap) == -8, "plus (2,1) fixed point")

    # ---- leg 4: mutation tooth — drop the +1 (c := 0) -------------------
    # With the additive constant removed the "pin" 2^{hN} | U_j*Q must break
    # on real occurrences.  Find one violation and confirm the tooth fires.
    fired = False
    for x in range(3, 2001, 2):
        blks, anchs = blocks_of(x, 60)
        n = len(blks)
        for j in range(0, n - 3):
            P = (blks[j],)
            h = 0
            while j + h + 2 <= n and blks[j + h + 1] == P[0]:
                h += 1
            if h < 2:
                continue
            NP = sum(d + g for d, g in P)
            DP = P[0][0]
            QP = 2 ** NP - 3 ** DP
            Uj = 2 * (anchs[j] + 1)
            if Uj * QP != 0 and v2(Uj * QP) < (h + 1) * NP:
                fired = True
                print(f"MUTATION drop_plus_one fired: x={x} P={P} hh={h+1} "
                      f"v2(U*Q)={v2(Uj*QP)} < {(h+1)*NP}")
                break
        if fired:
            break
    ck(fired, "mutation tooth did not fire")

    print(f"PIN MAC PROBE PASS: checks={CHECKS}; pins={pins}; "
          f"min_pin_slack={min_slack}; mac_steps={mac_steps}; max_a2_run_h={max_h}")


if __name__ == "__main__":
    main()
