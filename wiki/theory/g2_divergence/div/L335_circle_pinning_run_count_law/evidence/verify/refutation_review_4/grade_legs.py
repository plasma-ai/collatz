#!/usr/bin/env python3
"""Grader's own tests of the L335 report's attacks and weakest steps.

Grader's check for the refutation review of
wiki/theory/g2_divergence/div/L335_circle_pinning_run_count_law/ (statement
field, _proof.md, evidence/main.py), as frozen at 2026-11-11T00:28:46Z; graded
2026-11-11 (UTC) by a fresh-context grader. Standard library only; exact
integer and Fraction arithmetic in every verdict path; deterministic; exit 1
on any failure. It imports nothing from the subject, the shim or the review.

Predictions, written before the first run:

K1. Arc-residue route for (c), (d), (e). For odd x in an arc A of the
    complement of S_{L-1} with word w = (v_0..v_{L-2}) and E = sum(w),
    dwell_j(x) >= L iff x == r_A (mod 2^{E+1}), where r_A is the one class
    with 3^{L-1} x + c_w == 2^E (mod 2^{E+1}) (c_0 = 0, c_{i+1} = 3 c_i + 2^{e_i},
    e_i = v_0 + ... + v_{i-1}). So N_j(L) is an exact count of one residue
    class per arc, computable at any j.
    K1a: these counts equal brute-force forward counts for every j <= 20 and
         every L >= 2 (prediction: equal).
    K1b: for j = 2..J1 and every L >= 2, N_j(L) <= 2^{j-E_min(L)} + L
         (prediction: holds).
    K1c: H_j = N_j(L*(j)) <= L*(j) (prediction: holds, with H_j = 0 as data).
    K1d: for every 2 <= L_0 < L*(j), the exact block mass (layer identity)
         over 2^j is <= delta'(L_0) + Q_j(L_0) 2^{-j} (prediction: holds).
    K1e: the word at each arc's left endpoint equals the open arc's word
         (right-continuity; prediction: holds).
K2. p_j(m) by front extension with inverse branches (I_{a.w} = cell_a meet
    g_a(I_w)), a third route beside the subject's forward cylinders and the
    reviewer's backward cut chain. Predictions for j = 2..40, m <= 60:
    p_j(m) <= m + 1; p nondecreasing in m; equality on 3 <= j <= 16, m <= 20
    and at m = L*(j) - 1 for j = 2..16; p_2(m) = 3 for m >= 2; first failure
    of equality exactly at j = 2: m = 3, j = 3: m = 51, j = 5: m = 47, and
    none for every other j <= 40 up to m = 60 (the reviewer's datum).
K3. The seven-point comparison for all j: W(L-1) >= L + 1 for 6 <= L <= 500
    (with W(L-1) - L nondecreasing, so for all L >= 6 by the recurrence), and
    for L = 2..5 the old law is smaller exactly at the seven points, decided
    for all j because both sides are explicit in t = 2^{j-E_min(L)} and
    old - new is increasing in t once 2t >= 1 (prediction: holds).
K4. The report's (g) witness: 825 -> 619 -> 929 -> 697 -> 523 -> 785 -> 589
    in B_9 with letters 2,1,2,2,1,2, exit by v = 3 to 221, dwell 7 < L*(9) = 8,
    and (2/3) log2(512/7) < 4.2 (integer form 512^10 < 2^63 7^10)
    (prediction: holds, so a literal c = 2/3 per-dwell cap fails).
K5. Certificates: the tail closed forms equal exact partial sums plus an exact
    geometric remainder; the four delta' displays; Q_j <= L_0^2 + L*^2/2;
    the 13/12 certificate by the subject's own route (exact partial sum to
    j = 300 plus 1/301), and the true sum below 0.3552 by the tail
    (2/3)/301 + (5/3)/(2 301^2), from L*(j) <= (2/3)(j+1) + 5/3
    (prediction: all hold). As first written, this last sub-check compared
    the partial sum plus the subject's 1/301 tail with 0.3552; that tail
    gives 0.356214, so the first run failed on the grader's own mis-stated
    comparison, not on any claim. It now uses the sharper tail named here.
K6. Mutations of the reviewer's legs, outcomes stated in advance (each
    mutant runs from a scratch copy under tmp/mutants/):
      M1 leg1: sharpness range m <= 20 widened to m <= 55   -> C1 FAIL only
      M2 leg1: gamma_j shifted to (2^{j+2}+2)/3            -> A FAIL (exit 1)
      M3 leg2 --quick: residue modulus 2^E -> 2^{E+1}       -> PASS (true fact)
      M4 leg2 --quick: residue modulus 2^E -> 2^{E+2}       -> check 4 FAIL only
      M5 leg2 --quick: law (c) without the "+ L" term       -> PASS (census
                                                              never needs +L)
      M6 leg3: seven-point set without (5, 5)               -> check 3 FAIL only
      M7 leg3: 13/12 replaced by 3551/10000                 -> check 7 FAIL only
      M8 leg3: 13/12 replaced by 356/1000                   -> PASS

Run:  python3 -I -B grade_legs.py <review_folder>
Runtime: about 45 s (Python 3.13). It writes its mutant copies under
tmp/mutants/ beside this file.
"""

import math
import shutil
import subprocess
import sys
from fractions import Fraction as Q
from pathlib import Path

review = Path(sys.argv[1]).resolve()
here = Path(__file__).resolve().parent
failures = []
J1 = 160


def check(name, ok):
    print(f"  [{'ok' if ok else 'FAIL'}] {name}")
    if not ok:
        failures.append(name)


def e_min(length):
    m = length - 1
    return m + m // 2


def l_star(j):
    length = 2
    while e_min(length) < j + 1:
        length += 1
    return length


def gamma(j):
    return Q(2 ** (j + 2) - 1, 3)


def f(j, y):
    return (3 * y + 1) / (2 if y < gamma(j) else 4)


def letter(j, y):
    return 1 if y < gamma(j) else 2


def syr(x):
    y = 3 * x + 1
    v = (y & -y).bit_length() - 1
    return y >> v, v


def ceil_div(a, b):
    return -((-a) // b)


# ---------------------------------------------------------------- K1
def arc_residue_counts(j, top):
    """N_j(L) for L = 2..top by one residue class per arc (exact)."""
    lo, hi, g = Q(2 ** j), Q(2 ** (j + 1)), gamma(j)
    chain = [g]
    while len(chain) < top:
        y = chain[-1]
        pre = [x for x in ((2 * y - 1) / 3,) if lo <= x < g]
        pre += [x for x in ((4 * y - 1) / 3,) if g <= x < hi]
        if len(pre) > 1:
            raise RuntimeError("two preimages")
        if not pre:
            break
        chain.append(pre[0])
    cuts = sorted({lo} | set(chain[: top - 1]))
    ends = cuts[1:] + [hi]
    words, right_ok = [], True
    for a, b in zip(cuts, ends):
        y, z, word, left_word = (a + b) / 2, a, [], []
        for _ in range(top - 1):
            word.append(letter(j, y))
            left_word.append(letter(j, z))
            y, z = f(j, y), f(j, z)
        words.append(tuple(word))
        right_ok &= word == left_word
    counts = {}
    for length in range(2, top + 1):
        total = 0
        for (a, b), word in zip(zip(cuts, ends), words):
            w = word[: length - 1]
            c, e = 0, 0
            for v in w:
                c, e = 3 * c + 2 ** e, e + v
            modulus = 2 ** (e + 1)
            r = (2 ** e - c) * pow(3, -(length - 1), modulus) % modulus
            # integers x == r (mod modulus) with a <= x < b
            total += (ceil_div((b - r).numerator, (b - r).denominator * modulus)
                      - ceil_div((a - r).numerator, (a - r).denominator * modulus))
        counts[length] = total
    return counts, right_ok


def brute_counts(j):
    lo, hi = 2 ** j, 2 ** (j + 1)
    dwell = {}
    for x0 in range(lo + 1, hi, 2):
        # walk forward until a known point or an exit, then unwind
        path, x = [], x0
        while lo <= x < hi and x not in dwell:
            if x in path:
                raise RuntimeError(f"in-block cycle at j = {j}")
            path.append(x)
            x, _ = syr(x)
        d = dwell[x] if lo <= x < hi else 0
        for y in reversed(path):
            d += 1
            dwell[y] = d
    top = max(dwell.values())
    hist = [0] * (top + 2)
    for d in dwell.values():
        hist[d] += 1
    counts, running = {}, 0
    for length in range(top + 1, 0, -1):
        running += hist[length]
        counts[length] = running
    return counts, top


k1a = True
for j in range(2, 21):
    brute, top = brute_counts(j)
    arc, _ = arc_residue_counts(j, top + 2)
    k1a &= all(arc[length] == brute.get(length, 0) for length in range(2, top + 3))
    k1a &= arc[top + 2] == 0 and arc[top + 1] == 0
check("K1a. arc-residue N_j(L) == brute-force N_j(L), every j <= 20, every L >= 2", k1a)

k1b = k1c = k1d = k1e = True
hover_total = 0
worst_c = Q(0)
worst_e = Q(0)
max_dwell = {}
for j in range(2, J1 + 1):
    star = l_star(j)
    counts, right_ok = arc_residue_counts(j, star + 2)
    k1e &= right_ok
    # beyond L* + 1 every count is bounded by N(L* + 1); require it to vanish
    k1c &= counts[star + 1] == 0
    for length, n in counts.items():
        bound = Q(2 ** j, 2 ** e_min(length)) + length
        k1b &= n <= bound
        worst_c = max(worst_c, n / bound)
    h = counts[star]
    hover_total += h
    k1c &= h <= star
    max_dwell[j] = max([length for length, n in counts.items() if n > 0], default=1)
    for l0 in range(2, star):
        mass = l0 * (counts[l0] - counts[star]) + sum(
            counts[length] - counts[star] for length in range(l0 + 1, star))
        tail = (Q(12, 7) / 8 ** (l0 // 2) if l0 % 2 == 0
                else Q(5, 7) / 8 ** ((l0 - 1) // 2))
        delta_p = Q(l0, 2 ** e_min(l0)) + tail
        q_term = l0 ** 2 + sum(range(l0 + 1, star))
        bound = delta_p + Q(q_term, 2 ** j)
        k1d &= Q(mass, 2 ** j) <= bound
        worst_e = max(worst_e, Q(mass, 2 ** j) / bound)
check(f"K1b. (c) N_j(L) <= 2^(j-E_min(L)) + L, j = 2..{J1}, every L >= 2", k1b)
check(f"K1c. (d) H_j <= L*(j), and no dwell reaches L*(j)+1, j = 2..{J1}", k1c)
check(f"K1d. (e) exact block mass <= delta'(L_0) + Q_j 2^-j, j = 2..{J1}", k1d)
check(f"K1e. left endpoint word == open-arc word on every arc, j = 2..{J1}", k1e)
print(f"     data: total hover starts over j = 2..{J1}: {hover_total}; "
      f"worst (c) ratio {float(worst_c):.4f}; worst (e) ratio {float(worst_e):.4f}")
print("     data: L*(j) - max dwell at j = 20, 40, 80, 120, 160: "
      + ", ".join(str(l_star(j) - max_dwell[j]) for j in (20, 40, 80, 120, 160)))


# ---------------------------------------------------------------- K2
def p_front(j, m_max):
    lo, hi, g = Q(2 ** j), Q(2 ** (j + 1)), gamma(j)
    cells = {1: (lo, g), 2: (g, hi)}
    level = {(1,): cells[1], (2,): cells[2]}
    p = {1: len(level)}
    for m in range(2, m_max + 1):
        new = {}
        for word, (a, b) in level.items():
            for v, (ca, cb) in cells.items():
                ga, gb = (2 ** v * a - 1) / 3, (2 ** v * b - 1) / 3
                x0, x1 = max(ga, ca), min(gb, cb)
                if x0 < x1:
                    new[(v,) + word] = (x0, x1)
        level = new
        p[m] = len(level)
    return p


k2_bound = k2_mono = k2_sharp = True
first_fail = {}
for j in range(2, 41):
    p = p_front(j, 60)
    k2_bound &= all(p[m] <= m + 1 for m in p)
    k2_mono &= all(p[m] <= p[m + 1] for m in range(1, 60))
    if 3 <= j <= 16:
        k2_sharp &= all(p[m] == m + 1 for m in range(1, 21))
    if j <= 16:
        k2_sharp &= p[l_star(j) - 1] == l_star(j)
    if j == 2:
        k2_sharp &= all(p[m] == 3 for m in range(2, 61))
    first_fail[j] = next((m for m in range(1, 61) if p[m] < m + 1), None)
check("K2. p_j(m) <= m+1 and nondecreasing, j = 2..40, m <= 60 (front extension)",
      k2_bound and k2_mono)
check("K2. sharpness datum and p_2(m) = 3 reproduced by front extension", k2_sharp)
check("K2. first equality failures exactly {2: 3, 3: 51, 5: 47}, none else to m = 60",
      {j: m for j, m in first_fail.items() if m} == {2: 3, 3: 51, 5: 47})

# ---------------------------------------------------------------- K3
w = [1, 2, 3, 4]
while len(w) < 501:
    w.append(w[-2] + w[-3])
k3 = all(w[length - 1] >= length + 1 for length in range(6, 501))
k3 &= all(w[length] - length >= w[length - 1] - (length - 1) for length in range(6, 500))
old_wins = set()
for length in range(2, 6):
    E = e_min(length)
    for j in range(2, E + 12):
        t = Q(2 ** j, 2 ** E)
        new = t + length
        old = w[length - 1] * max(Q(1), 2 * t)
        if old < new:
            old_wins.add((j, length))
    # at j = E + 11, 2t >= 1 and old - new = t(2W - 1) - L, increasing in t
    t = Q(2 ** (E + 11), 2 ** E)
    k3 &= 2 * t >= 1 and t * (2 * w[length - 1] - 1) - length > 0
k3 &= old_wins == {(2, 3), (2, 4), (2, 5), (3, 4), (3, 5), (4, 5), (5, 5)}
check("K3. seven-point set exact for all j; W(L-1) >= L+1 for L >= 6", k3)

# ---------------------------------------------------------------- K4
x, run, letters = 825, [], []
while 2 ** 9 <= x < 2 ** 10:
    run.append(x)
    x, v = syr(x)
    letters.append(v)
k4 = run == [825, 619, 929, 697, 523, 785, 589]
k4 &= letters == [2, 1, 2, 2, 1, 2, 3] and x == 221
k4 &= len(run) == 7 < l_star(9) == 8
k4 &= 512 ** 10 < 2 ** 63 * 7 ** 10          # (2/3) log2(512/7) < 4.2
check("K4. (g) witness x = 825, j = 9: dwell 7, non-hover, above (2/3) log2(512/7)", k4)

# ---------------------------------------------------------------- K5
k5 = True
for l0 in range(2, 201):
    tail = Q(12, 7) / 8 ** (l0 // 2) if l0 % 2 == 0 else Q(5, 7) / 8 ** ((l0 - 1) // 2)
    K = 40
    partial = sum((Q(1, 2 ** e_min(length)) for length in range(l0 + 1, l0 + K + 1)), Q(0))
    # remainder: lengths l0+K+1, ... ; E_min rises by 3 every two lengths
    first = l0 + K + 1
    remainder = (Q(1, 2 ** e_min(first)) + Q(1, 2 ** e_min(first + 1))) * Q(8, 7)
    k5 &= partial + remainder == tail
displays = {5: Q(5, 56), 10: Q(73, 57344), 15: Q(55, 7340032), 20: Q(143, 1879048192)}
for l0, value in displays.items():
    tail = Q(12, 7) / 8 ** (l0 // 2) if l0 % 2 == 0 else Q(5, 7) / 8 ** ((l0 - 1) // 2)
    k5 &= Q(l0, 2 ** e_min(l0)) + tail == value
k5 &= Q(73, 57344) < Q(13, 10 ** 4) and Q(55, 7340032) < Q(8, 10 ** 6)
k5 &= Q(143, 1879048192) < Q(8, 10 ** 8)
for j in range(2, 1001):
    star = l_star(j)
    for l0 in range(2, star):
        k5 &= 2 * (l0 ** 2 + sum(range(l0 + 1, star))) <= 2 * l0 ** 2 + star ** 2
partial = sum((Q(l_star(j), (j + 1) ** 3) for j in range(2, 301)), Q(0))
k5 &= all((Q(2, 3) / n ** 2 + Q(3, n ** 3) <= Q(1, n ** 2)) == (n >= 9) for n in range(2, 400))
k5 &= partial + Q(1, 301) <= Q(13, 12)
# the true sum is far below 13/12: for n = j + 1 >= 302, L*(j) <= (2/3) n + 5/3,
# sum_{n >= 302} 1/n^2 < 1/301 and sum_{n >= 302} 1/n^3 < 1/(2 301^2)
k5 &= all(3 * l_star(j) <= 2 * (j + 1) + 5 for j in range(2, 5001))
sharp_total = partial + Q(2, 3) / 301 + Q(5, 3) / (2 * 301 ** 2)
k5 &= sharp_total < Q(3552, 10000)
check("K5. tails, delta' displays, Q_j bound, 13/12 certificate (subject's route)", k5)
print(f"     data: sum_(j=2..300) L*(j)/(j+1)^3 = {float(partial):.6f}; "
      f"plus 1/301 = {float(partial + Q(1, 301)):.6f}; "
      f"plus the sharper tail = {float(sharp_total):.6f}")

# ---------------------------------------------------------------- K6
mutants = here / "tmp" / "mutants"
if mutants.exists():
    shutil.rmtree(mutants)
mutants.mkdir(parents=True)


def mutate(leg, label, old, new):
    text = (review / f"{leg}.py").read_text(encoding="utf-8")
    if text.count(old) != 1:
        raise RuntimeError(f"{label}: mutation site not unique in {leg}")
    path = mutants / f"{label}_{leg}.py"
    path.write_text(text.replace(old, new), encoding="utf-8")
    return path


def run_mutant(path, quick=False):
    args = ["nice", "-n", "10", sys.executable, "-I", "-B", str(path)]
    done = subprocess.run(args + (["--quick"] if quick else []), cwd=mutants,
                          capture_output=True, text=True)
    failed = [line.split("] ", 1)[1] for line in done.stdout.splitlines()
              if line.startswith("  [FAIL]")]
    return done.returncode, failed


cases = [
    ("M1", "leg1_circle_complexity", "for m in range(1, min(20, M) + 1):",
     "for m in range(1, min(55, M) + 1):", False, ["C1."]),
    ("M2", "leg1_circle_complexity", "return Q(2 ** (j + 2) - 1, 3)",
     "return Q(2 ** (j + 2) + 2, 3)", False, None),
    ("M3", "leg2_block_census", "r = x % (2 ** e_sum)",
     "r = x % (2 ** (e_sum + 1))", True, []),
    ("M4", "leg2_block_census", "r = x % (2 ** e_sum)",
     "r = x % (2 ** (e_sum + 2))", True, ["4."]),
    ("M5", "leg2_block_census", "law_ok &= count * 2 ** E <= 2 ** j + length * 2 ** E",
     "law_ok &= count * 2 ** E <= 2 ** j", True, []),
    ("M6", "leg3_counts_certificates",
     "seven = {(2, 3), (2, 4), (2, 5), (3, 4), (3, 5), (4, 5), (5, 5)}",
     "seven = {(2, 3), (2, 4), (2, 5), (3, 4), (3, 5), (4, 5)}", False, ["3."]),
    ("M7", "leg3_counts_certificates", "ok = total_upper <= Q(13, 12)",
     "ok = total_upper <= Q(3551, 10000)", False, ["7."]),
    ("M8", "leg3_counts_certificates", "ok = total_upper <= Q(13, 12)",
     "ok = total_upper <= Q(356, 1000)", False, []),
]
for label, leg, old, new, quick, expected in cases:
    code, failed = run_mutant(mutate(leg, label, old, new), quick)
    if expected is None:
        ok = code == 1 and any(name.startswith("A.") for name in failed)
        outcome = f"exit {code}, failing: {[n.split(' ')[0] for n in failed]}"
    elif expected:
        ok = code == 1 and [n.split(" ")[0] for n in failed] == expected
        outcome = f"exit {code}, failing: {[n.split(' ')[0] for n in failed]}"
    else:
        ok = code == 0 and not failed
        outcome = f"exit {code}, passes"
    check(f"K6. {label} {leg}{' --quick' if quick else ''}: as predicted ({outcome})", ok)

print("FAILURES: " + ", ".join(failures) if failures else "ALL CHECKS PASS")
sys.exit(1 if failures else 0)
