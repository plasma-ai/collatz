#!/usr/bin/env python3
"""Fourth-implementation binding leg for the short-factor package: exact
re-derivation of every constant, certificate, LP gap, table entry, and
residual set the N9-N15 sections assert, written from the statements alone
(no code shared with the package leg, the LP leg, or the threshold leg).

R1  n_k table values cited by the package
R2  the five sharp + three original certificate inequalities, exact
R3  symbolic LP gaps A/B/g for the five words; r^g equals the hand constants
R4  Sturmian language through length 12 by LP feasibility; minimal forbidden set
R5  G(m) linear forms and M(H) table entries, exact
R6  theta_k in (0,1): exact 2-adic first-odd/first-even predictions (k<=400)
    plus a Fraction M-sandwich enclosure and the tail-sum identity (k<=60)
R7  residual enumerations for the five words by an independent orbit stepper,
    plus the height recurrence e_{i+1} = e_i + h_i - delta_{i+1} on real orbits
R8  U5 exact per-class disagreement sets: classes 2..24 scanned WHOLE, each
    disagreement set exactly {2 n_(k-1)}

All arithmetic is Fraction/int; no float enters any exit-determining test.
"""
from fractions import Fraction
import json
import sys

R = Fraction(3, 2)
NS = [0, 1]
while len(NS) <= 720:
    NS.append((3 * NS[-1] + 1) // 2)


def ell(x: int) -> int:
    lo, hi = 1, len(NS) - 1
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if NS[mid] <= x:
            lo = mid
        else:
            hi = mid - 1
    return lo


FAILS = []


def check(name: str, ok: bool, **content) -> None:
    print(f"{name}=" + ("PASS" if ok else "FAIL"))
    print(json.dumps(content, indent=1, default=str))
    if not ok:
        FAILS.append(name)


# ---------------------------------------------------------------- R1
cited = {1: 1, 6: 12, 7: 18, 8: 27, 10: 62, 11: 93, 12: 140, 14: 315, 30: 207381}
check("R1_NK_TABLE", all(NS[k] == v for k, v in cited.items()),
      values={k: NS[k] for k in cited})

# ---------------------------------------------------------------- R2
def rpow(a: int, b: int) -> Fraction:
    """r^(a + b*beta) = (3/2)^a * 2^b, beta = log_r 2."""
    return Fraction(3, 2) ** a * Fraction(2, 1) ** b


CONSTS = {
    "11": rpow(-3, 2),            # 32/27
    "121": rpow(-5, 3),           # 256/243
    "2222": rpow(7, -4),          # 2187/2048
    "2221222": rpow(12, -7),      # 531441/524288
    "1221221221": rpow(-17, 10),  # 2^27/3^17
}
cert_rows = [
    ("11 sharp (13/12)^2 < 32/27", Fraction(13, 12) ** 2 < CONSTS["11"]),
    ("121 sharp (63/62)^3 < 256/243", Fraction(63, 62) ** 3 < CONSTS["121"]),
    ("121 original (95/93)(71/70)(62/61) < 256/243",
     Fraction(95, 93) * Fraction(71, 70) * Fraction(62, 61) < CONSTS["121"]),
    ("2222 sharp 19/18 < 2187/2048", Fraction(19, 18) < CONSTS["2222"]),
    ("2222 original 18/17 < 2187/2048", Fraction(18, 17) < CONSTS["2222"]),
    ("2221222 sharp 94/93", Fraction(94, 93) < CONSTS["2221222"]),
    ("2221222 original 93/92", Fraction(93, 92) < CONSTS["2221222"]),
    ("1221221221 (316/315)^10 < 2^27/3^17",
     Fraction(316, 315) ** 10 < CONSTS["1221221221"]),
    ("const values", CONSTS["11"] == Fraction(32, 27)
     and CONSTS["121"] == Fraction(256, 243)
     and CONSTS["2222"] == Fraction(2187, 2048)
     and CONSTS["2221222"] == Fraction(531441, 524288)
     and CONSTS["1221221221"] == Fraction(2 ** 27, 3 ** 17)),
]
check("R2_CERTIFICATES", all(ok for _, ok in cert_rows),
      rows={label: ok for label, ok in cert_rows})

# ---------------------------------------------------------------- R3
# Linear forms a + b*beta as tuples (a, b); exact ordering via rpow vs 1.
def lf_cmp(u, v) -> int:
    a, b = u[0] - v[0], u[1] - v[1]
    if a == 0 and b == 0:
        return 0
    val = rpow(a, b)
    return 1 if val > 1 else -1


def lf_max(forms):
    m = forms[0]
    for f in forms[1:]:
        if lf_cmp(f, m) > 0:
            m = f
    return m


def lf_min(forms):
    m = forms[0]
    for f in forms[1:]:
        if lf_cmp(f, m) < 0:
            m = f
    return m


def AB(word: str):
    """A(w), B(w) as linear forms; labels are characters '1'/'2'."""
    S = 0
    ones, twos = [], []
    for i, ch in enumerate(word):
        tc = (-1 - S, 1 + i)  # t - c_i = (beta-1) - (S_i - i*beta)
        (ones if ch == "1" else twos).append(tc)
        S += int(ch)
    A = lf_max([(0, 0)] + ones)
    B = lf_min([(1, 0)] + twos)
    return A, B


def sturmian(word: str) -> bool:
    A, B = AB(word)
    return lf_cmp(A, B) < 0


gap_rows = {}
gap_ok = True
EXPECTED_G = {"11": (-3, 2), "121": (-5, 3), "2222": (7, -4),
              "2221222": (12, -7), "1221221221": (-17, 10)}
for w, gexp in EXPECTED_G.items():
    A, B = AB(w)
    g = (A[0] - B[0], A[1] - B[1])
    ok = (g == gexp) and (rpow(*g) == CONSTS[w]) and not sturmian(w)
    gap_ok &= ok
    gap_rows[w] = {"g": f"{g[0]}+{g[1]}*beta", "r^g": str(rpow(*g)), "ok": ok}
check("R3_LP_GAPS", gap_ok, rows=gap_rows)

# ---------------------------------------------------------------- R4
counts = {}
minimal_forbidden = []
for m in range(1, 13):
    n_sturm = 0
    for idx in range(2 ** m):
        word = "".join("12"[(idx >> j) & 1] for j in range(m))
        if sturmian(word):
            n_sturm += 1
        elif m == 1 or (sturmian(word[1:]) and sturmian(word[:-1])):
            minimal_forbidden.append(word)
    counts[m] = n_sturm
minimal_forbidden.sort(key=lambda w: (len(w), w))
check("R4_STURMIAN_THROUGH_12",
      counts == {m: m + 1 for m in range(1, 13)}
      and minimal_forbidden == ["11", "121", "2222", "2221222", "1221221221"],
      factor_counts=counts, minimal_forbidden=minimal_forbidden)

# ---------------------------------------------------------------- R5
import math

BETA_F = math.log(2) / math.log(1.5)  # guess only; every decision is exact


def floor_kbeta(k: int) -> int:
    n = int(k * BETA_F)
    while lf_cmp((-n - 1, k), (0, 0)) >= 0:  # k*beta - (n+1) >= 0
        n += 1
    while lf_cmp((-n, k), (0, 0)) < 0:       # k*beta - n < 0
        n -= 1
    return n


def dist_kbeta(k: int):
    """|| k*beta || as a linear form."""
    n = floor_kbeta(k)
    lo = (-n, k)          # k*beta - n  in (0,1)
    hi = (n + 1, -k)      # n+1 - k*beta in (0,1)
    return lo if lf_cmp(lo, hi) < 0 else hi


def G(m: int):
    return lf_min([dist_kbeta(k) for k in range(1, m + 1)])


EXPECTED_GM = {2: (2, -1), 3: (-5, 3), 4: (-5, 3), 7: (12, -7), 12: (12, -7),
               20: (12, -7), 24: (-41, 24), 31: (53, -31)}
g_ok = all(G(m) == f for m, f in EXPECTED_GM.items())


def M_of_H(H: int, cap: int = 60) -> int:
    eps_base = 1 + Fraction(1, NS[H])
    best = 0
    for m in range(1, cap):
        if eps_base ** m <= rpow(*G(m)):
            best = m
        else:
            break
    return best


EXPECTED_MH = {10: 3, 12: 6, 16: 9, 17: 14, 18: 21, 20: 30, 24: 38, 25: 57}
mh = {H: M_of_H(H) for H in EXPECTED_MH}
check("R5_G_AND_FENCE_TABLES", g_ok and mh == EXPECTED_MH,
      G_forms={m: f"{f[0]}+{f[1]}*beta" for m, f in EXPECTED_GM.items()},
      M_of_H=mh)

# ---------------------------------------------------------------- R6
def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


pred_ok = True
for k in range(1, 401):
    fo = k
    while NS[fo] % 2 == 0:
        fo += 1
    fe = k
    while NS[fe] % 2 == 1:
        fe += 1
    if fo - k != v2(NS[k]) or fe - k != v2(NS[k] + 1):
        pred_ok = False
        break

K = 300
MLO = Fraction(NS[K], 1) / R ** K
MHI = MLO + R ** (-K)
enc_ok, tail_ok = True, True
for k in range(1, 61):
    tlo = MLO * R ** k - NS[k]
    thi = MHI * R ** k - NS[k]
    if not (0 < tlo and thi < 1):
        enc_ok = False
    # tail-sum identity: theta_k = (1/2) sum_{i>=0} eps_{k+i} (2/3)^{i+1}
    part = sum(Fraction(NS[k + i] % 2, 1) * Fraction(2, 3) ** (i + 1)
               for i in range(0, K - k)) / 2
    tail = Fraction(2, 3) ** (K - k)
    if not (part <= thi and tlo <= part + tail):
        tail_ok = False
check("R6_THETA_INTERIOR", pred_ok and enc_ok and tail_ok,
      first_odd_eq_k_plus_v2_nk="k<=400", first_even_eq_k_plus_v2_nk1="k<=400",
      enclosure_0_lt_theta_lt_1="k<=60 via Fraction M-sandwich at K=300",
      tail_sum_identity_consistent=tail_ok)

# ---------------------------------------------------------------- R7
def offsets_from(x0: int, m: int):
    """First m even-pass (offset, output-height) pairs starting at even x0."""
    x = x0
    out = []
    for _ in range(m):
        y = x // 2
        out.append((ell(x) - ell(y), ell(y)))
        x = y
        while x % 2:
            x = (3 * x + 1) // 2
    return out


RESIDUALS = {
    "11": (NS[8], [2, 4], 1),
    "121": (NS[14], [6, 10, 16, 24, 26, 40], 4),
    "2222": (NS[7], [], None),
    "2221222": (NS[11], [], None),
    "1221221221": (NS[30], None, 5),  # 30 sources, checked by count + digest
}
res_ok = True
res_rows = {}
long_sources = []
for w, (bound, expected, maxmin) in RESIDUALS.items():
    m = len(w)
    target = tuple(int(c) for c in w)
    found = []
    mm = 0
    for x0 in range(2, bound, 2):
        seq = offsets_from(x0, m)
        if tuple(d for d, _ in seq) == target:
            found.append(x0)
            mm = max(mm, min(e for _, e in seq))
    if w == "1221221221":
        long_sources = found
        ok = len(found) == 30 and mm == 5
    else:
        ok = found == expected and (maxmin is None or mm == maxmin)
    res_ok &= ok
    res_rows[w] = {"bound": bound, "sources": len(found), "max_min_height": mm,
                   "ok": ok}
EXPECTED_LONG = [306, 312, 314, 456, 458, 460, 472, 688, 692, 696, 698, 708,
                 1040, 1044, 1048, 1050, 1056, 1058, 1064, 1568, 1576, 1578,
                 1584, 1588, 2304, 2368, 2384, 2388, 3584, 5376]
res_ok &= (long_sources == EXPECTED_LONG)

# height recurrence and append-1 composition on real orbits
hr_ok = True
for seed in range(3, 2001):
    x = seed
    prev = None
    for _ in range(300):
        if x % 2:
            x = (3 * x + 1) // 2
            continue
        y = x // 2
        k, e = ell(x), ell(y)
        if prev is not None:
            pe, ph = prev
            if k != pe + ph or e != pe + ph - (k - e):
                hr_ok = False
        # count odd steps to the next even source
        z, h = y, 0
        while z % 2:
            z = (3 * z + 1) // 2
            h += 1
        prev = (e, h)
        x = z
        if x == 2 and seed != 2:
            break
check("R7_RESIDUALS_AND_HEIGHT_LAW", res_ok and hr_ok,
      rows=res_rows, long_sources_match=long_sources == EXPECTED_LONG,
      height_recurrence_seeds="3..2000", height_recurrence_ok=hr_ok)

# ---------------------------------------------------------------- R8
u5_ok = True
u5_rows = {}
for k in range(2, 25):
    lo_th = MLO * R ** (k - 1)
    hi_th = MHI * R ** (k - 1)
    dis = []
    start = NS[k] if NS[k] % 2 == 0 else NS[k] + 1
    for x in range(start, NS[k + 1], 2):
        y = x // 2
        realized = y >= NS[k - 1]
        if Fraction(y, 1) >= hi_th:
            ideal = True
        elif Fraction(y, 1) < lo_th:
            ideal = False
        else:
            u5_ok = False  # undecidable integer: must not happen
            continue
        if realized != ideal:
            dis.append(x)
    ok = dis == [2 * NS[k - 1]]
    u5_ok &= ok
    u5_rows[k] = {"disagreements": dis, "ok": ok}
check("R8_U5_EXACT_CLASSES", u5_ok,
      classes="2..24 scanned whole",
      every_class_exactly_one_at_2nk1=all(r["ok"] for r in u5_rows.values()))

print("STATUS=" + ("PASS" if not FAILS else "FAIL " + ",".join(FAILS)))
sys.exit(0 if not FAILS else 1)
