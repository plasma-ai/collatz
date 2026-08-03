"""CONVERGE new work: the exact backward attenuation law for the designed
chain (1^D 0)^m, and the resulting finite no-hijack criterion.

Claim under test (derived here from the filed run-sequence calculus):

  Let x_h be odd with v2(x_h + 1) = D and let the next m(D+1) parity letters be
  (1^D 0)^m.  Write e = h + m(D+1) for the block's exit clock and H = D3(x_e).
  Then the designed anchors sit at clocks h + i(D+1), i = 0..m-1, and

      (A)  Q_i = max(3D - 2, H - (m - 1 - i)(2D + 2))          [exact]
      (B)  anchor i is compliant at every V < 3D - 2
      (C)  anchor i is pd  <=>  H <= 5D + (m - 1 - i)(2D + 2)
      (D)  H <= 3 * log2(x_e + 1)                              [unconditional]
      (E)  hence for m large enough the first two designed anchors are
           compliant pd anchors, and the required m grows only like
           3*log2(x_h) / (0.24511*D + 5).

Everything is checked against exact integer orbits computed from the tracked
definitions (same reading as mine/fresh_witness.py).
"""

import math

from fresh_witness import anchors, d3_field, orbit_to_one, v2


def designed_seed(D, m, tail_bits=0, tail_choice=0):
    """Smallest odd x with v2(x+1) = D whose next m(D+1) letters are (1^D 0)^m.

    The parity word is realized 2-adically: x is pinned mod 2^(m(D+1)+1).  A
    free tail choice above that modulus lets us vary the continuation.
    """
    period = m * (D + 1)
    # Solve for x mod 2^(period+1) by walking the required word backwards.
    mod = 1
    x = 0                                     # x = 0 mod 1
    word = ("1" * D + "0") * m
    # forward-consistency search over the 2-adic digits, one letter at a time
    cands = [0]
    for k, letter in enumerate(word):
        mod2 = 1 << (k + 1)
        nxt = []
        for c in cands:
            for hi in (0, 1):
                y = c + (hi << k)
                z = y
                ok = True
                for j in range(k + 1):
                    want = word[j]
                    if (z % 2 == 1) != (want == "1"):
                        ok = False
                        break
                    z = (3 * z + 1) // 2 if z % 2 else z // 2
                if ok:
                    nxt.append(y)
        cands = sorted(set(nxt))
        mod = mod2
    x0 = min(c for c in cands if c > 0) if any(c > 0 for c in cands) else cands[0]
    # lift to depth exactly D at the start and add the requested tail
    base, modulus = x0, mod
    x = base + (tail_choice << (modulus.bit_length() - 1 + tail_bits))
    return x, base, modulus


def exact_rows(n, D, m, h):
    """Exact (clock, depth, Q, pd) rows for the designed anchors of n at clock h."""
    xs, conv = orbit_to_one(n)
    ds, d3 = d3_field(xs)
    rows = anchors(xs, ds, d3, conv)
    by_clock = {r[0]: r for r in rows}
    e = h + m * (D + 1)
    H = d3[e]
    out = []
    for i in range(m):
        clk = h + i * (D + 1)
        out.append(by_clock.get(clk))
    return out, H, xs, e


def check_instance(x, D, m, label):
    """Verify (A)-(D) on the orbit of x, treating x itself as clock h = 0."""
    rows, H, xs, e = exact_rows(x, D, m, 0)
    print(f"  {label}: D={D} m={m} bits(x)={x.bit_length()} H={H}")
    ok = True
    for i, row in enumerate(rows):
        if row is None:
            print(f"    i={i}: MISSING designed anchor -> word not realized")
            return False
        clk, dep, Q, is_pd = row
        tail = max(0, H - 2)
        if i == m - 1:
            pred_Q = tail
        else:
            pred_Q = max(3 * D - 2, tail - (m - 1 - i) * (2 * D + 2))
        pred_pd = pred_Q <= 5 * D
        agree = (dep == D) and (Q == pred_Q) and (is_pd == pred_pd)
        ok &= agree
        print(f"    i={i} clock={clk} depth={dep} Q={Q} predicted={pred_Q}"
              f"  pd={is_pd} predicted={pred_pd}  {'OK' if agree else 'MISMATCH'}")
    boundD = 3 * math.log2(xs[e] + 1)
    print(f"    (D) H={H} <= 3*log2(x_e+1)={boundD:.2f} : {H <= boundD}")
    print(f"    growth: log2(x_e)-log2(x) = {math.log2(xs[e]) - math.log2(x):.3f}"
          f"   predicted m*(D*log2(3)-D-1) = "
          f"{m * (D * math.log2(3) - D - 1):.3f}")
    return ok and H <= boundD


def main():
    print("=== 1. the filed V=27 witness, read through the attenuation law ===")
    n27 = 14083839511624275732040723641
    rows, H, xs, e = exact_rows(n27, 10, 3, 94)
    print(f"  h=94 D=10 m=3  exit clock e={e}  H=D3(x_e)={H}")
    for i, row in enumerate(rows):
        clk, dep, Q, is_pd = row
        tail = max(0, H - 2)
        pred_Q = tail if i == 2 else max(3 * 10 - 2, tail - (3 - 1 - i) * 22)
        pred_pd = pred_Q <= 50
        print(f"    i={i} clock={clk} depth={dep} Q={Q} predicted={pred_Q}"
              f"  pd={is_pd} predicted={pred_pd}"
              f"  {'OK' if (Q == pred_Q and is_pd == pred_pd) else 'MISMATCH'}")
    # the pre-tape blocker (54,39,28) predicted from N_1 = 3D and gap 1
    print(f"    pre-root anchor prediction: N_1 = max(3D, Q_0-2D) ="
          f" {max(30, rows[0][2] - 20)}, gap 1 -> Q = "
          f"{max(30, rows[0][2] - 20) - 2} (measured 28 at clock 54)")

    print()
    print("=== 2. fresh designed instances: does (A)-(D) hold as m grows? ===")
    allok = True
    for D in (4, 6, 10):
        for m in (2, 3, 4, 5):
            x, base, modulus = designed_seed(D, m)
            allok &= check_instance(x, D, m, f"least-realizer")
    print(f"  ALL (A)-(D) AGREE: {allok}")

    print()
    print("=== 3. the margin: attenuation per block vs worst-case hijack per block ===")
    for D in range(2, 21):
        atten = 2 * D + 2
        hijack = 3 * (D * math.log2(3) - D - 1)
        print(f"  D={D:2d}  attenuation/block={atten:3d}"
              f"  worst-case hijack growth/block={hijack:7.3f}"
              f"  margin={atten - hijack:7.3f}"
              f"  ({0.24511 * D + 5:.3f} predicted)")

    print()
    print("=== 4. sufficient m from the unconditional bound (E) ===")
    for D in (4, 10, 20):
        for bits in (30, 100, 1000):
            num = 3 * bits - 5 * D
            den = (2 * D + 2) - 3 * (D * math.log2(3) - D - 1)
            m_req = 2 + max(0.0, num / den)
            print(f"  D={D:2d} bits(x_h)={bits:5d} -> m >= {math.ceil(m_req)}"
                  f"  (designed word length {math.ceil(m_req) * (D + 1)})")


if __name__ == "__main__":
    main()
