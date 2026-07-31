"""NEW WORK (CONVERGE attack leg): extended post-tape universality.

The attack's POST_TAPE_UNIVERSALITY.md covers PARITY data only and explicitly
leaves open "a general theorem for all bank-conditioned exit classes,
especially transient bank-rise exits".  This script tests the extension:

  On the Mersenne post-tape family, q may be taken ANYWHERE in its residue
  class mod 2^H (q -> q + t*2^H, still odd, still solving f(q) = R(w)).
  As t grows, y = (9^q-1)/8 -> infinity while its length-H parity word (hence
  every depth and every gap COMPLETED inside the window) is FIXED.  pd flags
  and clearances read data beyond the window and are NOT claimed fixed
  across the class (the card's CLEARANCE FENCE); this script checks the
  completed in-window data only, at the t-values it enumerates.
  THEOREM U's window then pins the bank comparison:

      m' <= m   <==>   (2^{d'+g} - 3^d) * m >= 2^g - 1,

  so once m >= 2^g - 1 (automatic for large t) the comparison is exactly
  sign(2^{d'+g} - 3^d) -- a WORD-DETERMINED quantity.  Likewise
  m_i = (3^{O_i} y + C_i + 2^{r_i}) / 2^{r_i + d_i}, so v_3(m_i) equals the
  word-determined v_3(C_i + 2^{r_i}) whenever that is < O_i.

  Hence bank comparisons, regime/exit classification, exit type and 3-adic
  writes are all realized post-tape with access payment exactly 0.

Everything is verified against the ACTUAL integer orbit of n = 2^{2q}-1.
"""
from __future__ import annotations

import json
import os
import sys
import tempfile


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def v3(n: int) -> int:
    c = 0
    while n % 3 == 0:
        n //= 3
        c += 1
    return c


def parity_word(x: int, H: int) -> tuple:
    out = []
    for _ in range(H):
        out.append(x & 1)
        x = T(x)
    return tuple(out)


def f(q: int) -> int:
    return (9 ** q - 1) // 8


def minimal_lift(w: tuple) -> int:
    """R(w): the unique residue in [0,2^H) whose first H parities are w."""
    H = len(w)
    for r in range(1 << H):
        if parity_word(r, H) == w:
            return r
    raise AssertionError("no lift")


def word_hops(w: tuple):
    """Anchor hops COMPLETE inside the word: (r, d, g) with the 0-run
    terminated by a 1 strictly inside w.  Derived from w alone."""
    H = len(w)
    rows, r = [], 0
    while r < H:
        if w[r] == 1 and (r == 0 or w[r - 1] == 0):
            d = 0
            while r + d < H and w[r + d] == 1:
                d += 1
            g = 0
            while r + d + g < H and w[r + d + g] == 0:
                g += 1
            if r + d + g < H and w[r + d + g] == 1:      # gap terminated in-word
                dn = 0
                while r + d + g + dn < H and w[r + d + g + dn] == 1:
                    dn += 1
                if r + d + g + dn < H:                   # next depth complete too
                    rows.append((r, d, g, dn))
                else:
                    break
            else:
                break
        r += 1
    return rows


def window_anchors(x0: int, w: tuple):
    """The same hops, read off the ACTUAL orbit of x0, with THEOREM U asserted."""
    xs = [x0]
    for _ in range(len(w) + 8):
        xs.append(T(xs[-1]))
    rows = []
    for (r, d, g, dn_w) in word_hops(w):
        assert v2(xs[r] + 1) == d, ("depth", r, d, v2(xs[r] + 1))
        m = (xs[r] + 1) >> d
        assert v2(3 ** d * m - 1) == g, ("gap", r, g, v2(3 ** d * m - 1))
        xn = xs[r + d + g]
        dn = v2(xn + 1)
        assert dn == dn_w, ("next depth", r, dn, dn_w)
        mn = (xn + 1) >> dn
        assert mn * 2 ** (dn + g) == 3 ** d * m + (2 ** g - 1)
        rows.append((r, d, m, g, dn, mn))
    return rows


def cylinder_C(w: tuple):
    """C_N and O_N from identity (1): C_{N+1} = 3^{w_N} C_N + w_N 2^N."""
    C, O, Cs, Os = 0, 0, [0], [0]
    for N, wN in enumerate(w):
        C = 3 ** wN * C + wN * 2 ** N
        O += wN
        Cs.append(C)
        Os.append(O)
    return Cs, Os


TEST_WORDS = [
    (1, 1, 1, 0, 1, 0, 0, 1),
    (1, 0, 1, 1, 0, 1, 0, 1),
    (1, 1, 1, 1, 1, 1, 0, 0),
    (1, 0, 0, 1, 0, 0, 1, 0),
    (1, 1, 0, 1, 1, 1, 1, 0, 1, 1),
    (1, 1, 1, 1, 1, 1, 1, 1, 1, 1),
]

report = []
fails = []
for w in TEST_WORDS:
    H = len(w)
    mod = 1 << H
    R = minimal_lift(w)
    q0 = next(q for q in range(1, mod, 2) if f(q) % mod == R % mod)
    Cs, Os = cylinder_C(w)
    # word-determined predictions
    minrows = window_anchors(R, w)
    pred = []
    for (r, d, m, g, dn, mn) in minrows:
        sign = 1 if 2 ** (dn + g) > 3 ** d else -1        # predicted bank direction
        pv3 = v3(Cs[r] + 2 ** r) if (Cs[r] + 2 ** r) else None
        pred.append({"r": r, "d": d, "g": g, "d_next": dn,
                     "bank_pred": "m'<=m" if sign > 0 else "m'>m",
                     "v3_pred": pv3, "O_r": Os[r]})
    per_t = []
    for t in range(0, 4):
        q = q0 + t * mod
        n = (1 << (2 * q)) - 1
        y = f(q)
        # the orbit claim
        x = n
        for _ in range(2 * q + 3):
            x = T(x)
        if x != y:
            fails.append(f"w={w} t={t}: T^(2q+3)(n) != y")
        if parity_word(y, H) != w:
            fails.append(f"w={w} t={t}: parity word of y != w")
        if (n >> (2 * q)) != 0:
            fails.append(f"w={w} t={t}: n has a bit at index >= 2q")
        rows = window_anchors(y, w)
        if [(r, d, g, dn) for (r, d, m, g, dn, mn) in rows] != \
           [(p["r"], p["d"], p["g"], p["d_next"]) for p in pred]:
            fails.append(f"w={w} t={t}: window depth/gap data differs from the word's")
        obs = []
        for (row, p) in zip(rows, pred):
            (r, d, m, g, dn, mn) = row
            bank = "m'<=m" if mn <= m else "m'>m"
            if bank != p["bank_pred"]:
                fails.append(f"w={w} t={t} r={r}: bank {bank} != predicted "
                             f"{p['bank_pred']} (m={m.bit_length()} bits)")
            got_v3 = v3(m)
            if p["v3_pred"] is not None and p["v3_pred"] < p["O_r"] and got_v3 != p["v3_pred"]:
                fails.append(f"w={w} t={t} r={r}: v3(m)={got_v3} != predicted "
                             f"{p['v3_pred']} (O_r={p['O_r']})")
            obs.append({"r": r, "bank": bank, "v3_m": got_v3,
                        "regime": (g == 1 and mn <= m),
                        "m_bits": m.bit_length()})
        # access payment over the whole window: bits of n at indices >= 2q+3
        access = sum((n >> k) & 1 for k in range(2 * q + 3, 2 * q + 3 + H))
        if access != 0:
            fails.append(f"w={w} t={t}: access payment {access} != 0")
        per_t.append({"t": t, "q": q, "n_bits": n.bit_length(),
                      "y_bits": y.bit_length(), "window_start": 2 * q + 3,
                      "access": access, "rows": obs})
    # the minimal lift, for contrast: its access payment is its own 1-bits
    min_access = bin(R).count("1")
    min_rows = []
    for (r, d, m, g, dn, mn) in minrows:
        min_rows.append({"r": r, "bank": "m'<=m" if mn <= m else "m'>m",
                         "v3_m": v3(m), "regime": (g == 1 and mn <= m),
                         "m_bits": m.bit_length()})
    report.append({"word": "".join(map(str, w)), "H": H, "R": R, "q0": q0,
                   "pred": pred, "per_t": per_t,
                   "minimal_lift": {"R": R, "access": min_access, "rows": min_rows}})
    stable = all(pt["rows"] == per_t[-1]["rows"] for pt in per_t[1:])
    agree_min = (min_rows == per_t[-1]["rows"])
    print(f"word {''.join(map(str,w))} (H={H}) R={R} q0={q0}: "
          f"{len(minrows)} in-window hops | post-tape access "
          f"{[pt['access'] for pt in per_t]} | minimal-lift access {min_access} | "
          f"bank/v3 stable across t: {stable} | matches minimal lift: {agree_min}")

print()
print("FAILURES:", len(fails))
for m in fails[:25]:
    print("  ", m)
with open(os.path.join(tempfile.gettempdir(), "extended_post_tape.json"), "w") as fh:
    json.dump({"failures": fails, "report": report}, fh, indent=1)
sys.exit(1 if fails else 0)
