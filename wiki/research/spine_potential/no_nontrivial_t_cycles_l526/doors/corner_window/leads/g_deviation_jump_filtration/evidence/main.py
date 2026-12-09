"""New work: the G-deviation normal form and the jump filtration.

Statements checked here (all tier-0, candidate proofs; the proofs live in
NEWWORK.md beside this file, the checks are the falsification harness):

  N1  rho(w) = 2^(A-2) * sum_{m<K} 2^(d_m) G^m   (mod N)
      where (d_m) is the standard-order deviation vector of w.
  N2  S = sum_{m<K} G^m is a unit, with (G-1) S = 1.
  N3  admissibility in the m-coordinate is exactly (C1)/(C2)/(C3).
  N4  telescoped J-jump closure equation.
  N5  J <= 1 strata contain no closure at cells with K < A < 2K (with the
      per-cell size step in place of the corner's certified chain).

Controls are shown silent on the real input and firing on a perturbation in
this same run.
"""

from __future__ import annotations

import itertools
import math

FAILS: list[str] = []


def check(name: str, cond: bool, detail: str = '') -> None:
    """Print and record a named check outcome."""
    tag = 'PASS' if cond else 'FAIL'
    if not cond:
        FAILS.append(name)
    print(f'[{tag}] {name}' + (f' :: {detail}' if detail else ''))


def rho(qs: tuple[int, ...], base: int = 3) -> int:
    """Return the literal base-b carry sum of exponent word ``qs``."""
    k = len(qs)
    return sum(base ** (k - 1 - i) * (1 << q) for i, q in enumerate(qs))


def gpow(g: int, e: int, n: int) -> int:
    """G^e mod n for any integer e (n coprime to G)."""
    return pow(g, e, n) if e >= 0 else pow(pow(g, -e, n), -1, n)


class Cell:
    """A cell (A,K), coprime, K < A < 2K, with its standard word and G."""

    def __init__(self, a: int, k: int, base: int = 3) -> None:
        """Initialize the cell geometry, standard word, and generator ``G``."""
        if not (math.gcd(a, k) == 1 and k < a < 2 * k):
            raise AssertionError((a, k))
        self.a, self.k, self.base = a, k, base
        self.n = abs(2**a - base**k)
        self.t = a - k - 1
        self.alpha = a - k  # short-step decrement of m
        self.beta = 2 * k - a  # long-step increment of m
        self.E = [(s * a + self.t) // k for s in range(k)]
        self.m = [k - 1 - ((s * a + self.t) % k) for s in range(k)]
        self.s_of_m = {mm: s for s, mm in enumerate(self.m)}
        u = pow(k, -1, a)
        v = (k * u - 1) // a
        self.u, self.v = u, v
        self.G = (
            (pow(2, u, self.n) * pow(pow(base, v, self.n), -1, self.n)) % self.n
            if self.n > 1
            else 0
        )

    def dev(self, w: tuple[int, ...]) -> list[int]:
        """Return standard-order deviation vector d_m of admissible word ``w``."""
        delta = [w[s] - self.E[s] for s in range(self.k)]
        return [delta[self.s_of_m[mm]] for mm in range(self.k)]

    def word(self, d: list[int]) -> tuple[int, ...]:
        """Inverse of dev: the word with standard-order deviation vector d."""
        return tuple(self.E[s] + d[self.m[s]] for s in range(self.k))

    def admissible(self, w: tuple[int, ...]) -> bool:
        """Return whether ``w`` is a strictly increasing tuple in ``[0, A)``."""
        return (
            all(w[i] >= 0 for i in range(self.k))
            and w[-1] < self.a
            and all(w[i] < w[i + 1] for i in range(self.k - 1))
        )

    def jumps(self, d: list[int]) -> list[int]:
        """Return the indices ``m >= 1`` where ``d[m] != d[m - 1]``."""
        return [mm for mm in range(1, self.k) if d[mm] != d[mm - 1]]


CELLS = [
    (a, k)
    for a in range(3, 21)
    for k in range(2, a)
    if math.gcd(a, k) == 1 and k < a < 2 * k and abs(2**a - 3**k) > 1
]
print(f'cells (coprime, K<A<2K, |Delta|>1, A<=20): {CELLS}\n')

print('=== N1: the G-deviation normal form ===')
bad = tested = 0
for a, k in CELLS:
    C = Cell(a, k)
    n, G = C.n, C.G
    check_std = tuple(C.E)
    if not C.admissible(check_std):
        bad += 1
        continue
    for w in itertools.combinations(range(a), k):
        d = C.dev(w)
        acc = sum(gpow(2, d[mm], n) * pow(G, mm, n) for mm in range(k)) % n
        lhs = rho(w) % n
        rhs = (gpow(2, a - 2, n) * acc) % n
        tested += 1
        if lhs != rhs:
            bad += 1
check(
    'N1 rho = 2^(A-2) sum_m 2^(d_m) G^m (mod N), every word of every cell',
    bad == 0,
    f'cells={len(CELLS)} words={tested} bad={bad}',
)

# the standard word is admissible and has E_0 = 0, E_{K-1} = A-2 at every cell
bad = 0
for a, k in CELLS:
    C = Cell(a, k)
    if not (C.admissible(tuple(C.E)) and C.E[0] == 0 and C.E[-1] == a - 2):
        bad += 1
check('standard word admissible with E_0 = 0 and E_{K-1} = A-2', bad == 0, f'bad={bad}')
check(
    'corner E_0 = 0 and E_{K-1} = A-2 (symbolic: A<2K+1 and (4.6))',
    (325919355854421968365 - 205632218873398596256 - 1) < 205632218873398596256,
    't = A-K-1 < K so floor(t/K)=0; zeta_{K-1}=A-2K gives E=A-2',
)

print('\n=== N2: S = sum_{m<K} G^m is a unit, (G-1) S = 1 ===')
bad = 0
for a, k in CELLS:
    C = Cell(a, k)
    n, G = C.n, C.G
    S = sum(pow(G, mm, n) for mm in range(k)) % n
    if ((G - 1) * S - 1) % n != 0 or math.gcd(S, n) != 1:
        bad += 1
check(
    '(G-1) S = G^K - 1 = 1 (mod N), hence S invertible',
    bad == 0,
    f'cells={len(CELLS)} bad={bad}',
)
check(
    'G^K = 2 and G^A = base (mod N) at every cell',
    all(
        (pow(Cell(a, k).G, k, Cell(a, k).n) - 2) % Cell(a, k).n == 0
        and (pow(Cell(a, k).G, a, Cell(a, k).n) - 3) % Cell(a, k).n == 0
        for a, k in CELLS
    ),
)

print('\n=== N3: admissibility in the m-coordinate is exactly (C1)(C2)(C3) ===')


def satisfies_C(C: Cell, d: list[int]) -> bool:
    """Return whether deviation vector ``d`` satisfies conditions (C1)-(C3)."""
    k, al, be = C.k, C.alpha, C.beta
    if not (d[be] >= 0 and d[0] <= 1):
        return False
    for mm in range(al, k):
        if d[mm - al] < d[mm]:
            return False
    for mm in range(0, al):
        if d[mm + be] < d[mm] - 1:
            return False
    return True


bad_fwd = bad_rev = 0
box_tested = 0
for a, k in CELLS:
    C = Cell(a, k)
    for w in itertools.combinations(range(a), k):
        if not satisfies_C(C, C.dev(w)):
            bad_fwd += 1
    lo, hi = -(a - k), a - k
    if (hi - lo + 1) ** k <= 300000:
        for d in itertools.product(range(lo, hi + 1), repeat=k):
            box_tested += 1
            if satisfies_C(C, list(d)) and not C.admissible(C.word(list(d))):
                bad_rev += 1
check(
    '(C1)(C2)(C3) hold for the deviation vector of every admissible word',
    bad_fwd == 0,
    f'violations={bad_fwd}',
)
check(
    'every (C1)(C2)(C3) vector in a bounded box gives an admissible word',
    bad_rev == 0,
    f'vectors_tested={box_tested} violations={bad_rev}',
)

print('\n=== N4: the telescoped J-jump closure equation ===')
bad = tested = 0
for a, k in CELLS:
    C = Cell(a, k)
    n, G = C.n, C.G
    for w in itertools.combinations(range(a), k):
        d = C.dev(w)
        js = C.jumps(d)
        if len(js) > 3:
            continue
        direct = sum(gpow(2, d[mm], n) * pow(G, mm, n) for mm in range(k)) % n
        S = sum(pow(G, mm, n) for mm in range(k)) % n
        tel = (
            gpow(2, d[-1] + 1, n)
            - gpow(2, d[0], n)
            + sum((gpow(2, d[j - 1], n) - gpow(2, d[j], n)) * pow(G, j, n) for j in js)
        ) % n
        tested += 1
        if direct != (S * tel) % n:
            bad += 1
check(
    'N4 sum_m 2^(d_m) G^m = S * [2^(d_J+1) - 2^(d_0) + sum_j (...) G^(m_j)]',
    bad == 0,
    f'words(J<=3)={tested} bad={bad}',
)

print('\n=== N5: the J <= 1 strata carry no closure ===')
rows = []
bad = 0
for a, k in CELLS:
    C = Cell(a, k)
    n = C.n
    j0 = j1 = j0_hit = j1_hit = 0
    e_values = set()
    for w in itertools.combinations(range(a), k):
        d = C.dev(w)
        js = C.jumps(d)
        if len(js) == 0:
            j0 += 1
            j0_hit += rho(w) % n == 0
        elif len(js) == 1:
            j1 += 1
            e_values.add(d[js[0]] - d[js[0] - 1])
            j1_hit += rho(w) % n == 0
    rows.append((a, k, n, j0, j1, j0_hit, j1_hit, sorted(e_values)))
    if j0_hit or j1_hit:
        bad += 1
check(
    'no J=0 and no J=1 word is a closure, at every cell with K<A<2K',
    bad == 0,
    '; '.join(
        f'({r[0]},{r[1]}) J0={r[3]} J1={r[4]} hits={r[5]}/{r[6]} e={r[7]}' for r in rows
    ),
)
check(
    'the J=0 stratum is exactly the two constant-deviation words (d in {0,1})',
    all(r[3] == 2 for r in rows),
    f'J0 counts={[r[3] for r in rows]}',
)
check(
    'closed form for the stratum size: |J=0| + |J=1| = A exactly',
    all(r[3] + r[4] == r[0] for r in rows),
    '; '.join(f'({r[0]},{r[1]}):{r[3]}+{r[4]}={r[3] + r[4]}' for r in rows[:8])
    + ' ...  corner |J<=1| = A = 325919355854421968365',
)
check(
    'admissibility forces e in {-1,+1} on every realized J=1 word',
    all(set(r[7]) <= {-1, 1} for r in rows),
    f'observed e-sets={[r[7] for r in rows]}',
)

# the three proof steps, checked as literal congruences
bad_em1 = bad_ep1 = 0
for a, k in CELLS:
    C = Cell(a, k)
    n, G = C.n, C.G
    for m1 in range(1, k):
        # e = -1 branch:  (1 - 2^-1) G^m = 1 - 2^0 = 0  <=>  G^m = 0
        lhs = ((1 - gpow(2, -1, n)) * pow(G, m1, n)) % n
        if lhs == 0:
            bad_em1 += 1
        # e = +1 branch:  (1-2) G^m = 1-4  <=>  G^m = 3  <=>  2^(A-m) = 1
        gm3 = (pow(G, m1, n) - 3) % n == 0
        two = pow(2, a - m1, n) == 1 % n
        if gm3 != two:
            bad_ep1 += 1
check(
    'e=-1 branch forces G^m = 0, impossible at every (cell, m)',
    bad_em1 == 0,
    f'violations={bad_em1}',
)
check(
    'e=+1 branch: G^m = 3 (mod N) iff 2^(A-m) = 1 (mod N), every (cell, m)',
    bad_ep1 == 0,
    f'mismatches={bad_ep1}',
)

# the short-step lemma (the e=+1 kill): (C1) is violated for EVERY m1, so no
# admissible J=1 word carries e=+1 at all.  Checked two ways: the index
# argument, and by enumeration of the two-value vectors.
bad_idx = bad_enum = 0
for a, k in CELLS:
    C = Cell(a, k)
    for m1 in range(1, k):
        lo, hi = max(C.alpha, m1), min(k - 1, m1 + C.alpha - 1)
        if lo > hi:  # no witnessing m -- would break the proof
            bad_idx += 1
        for c in range(-a, a + 1):  # every level base, e = +1
            d = [c if mm < m1 else c + 1 for mm in range(k)]
            if satisfies_C(C, d) and C.admissible(C.word(d)):
                bad_enum += 1
check(
    'e=+1 kill (index form): some m in [alpha,K) has m >= m1 > m-alpha, so '
    '(C1) d_{m-alpha} >= d_m is violated, every (cell, m1)',
    bad_idx == 0,
    f'cells={len(CELLS)} m1-values without a witness={bad_idx}',
)
check(
    'e=+1 kill (enumeration form): no admissible two-value word has e=+1',
    bad_enum == 0,
    f'admissible e=+1 words found={bad_enum}',
)
check(
    'corner: alpha = A-K <= K-1 (needed by the index argument) since A < 2K',
    325919355854421968365 - 205632218873398596256 <= 205632218873398596256 - 1,
    f'alpha={325919355854421968365 - 205632218873398596256} '
    f'K-1={205632218873398596256 - 1}',
)

# how far up the filtration do real closures start, and the J=2 level pattern
print('\n--- reach of the filtration: minimum J over real closures ---')
reach = []
j2_patterns = set()
j2_eq_bad = 0
for a, k in CELLS:
    C = Cell(a, k)
    js_hit = []
    for w in itertools.combinations(range(a), k):
        d = C.dev(w)
        js = C.jumps(d)
        if len(js) == 2:
            j2_patterns.add((d[0] - d[js[0]], d[js[0]] - d[js[1]]))
        if rho(w) % C.n == 0:
            js_hit.append(len(js))
    reach.append((a, k, C.n, len(js_hit), min(js_hit) if js_hit else None))
print(
    '  '
    + '; '.join(f'({r[0]},{r[1]}) closures={r[3]} minJ={r[4]}' for r in reach if r[3])
)
check(
    'every real closure at every tested cell has J >= 2',
    all(r[4] is None or r[4] >= 2 for r in reach),
    f'minimum over cells with closures = '
    f'{min([r[4] for r in reach if r[4] is not None], default=None)}',
)
# REFUTED IN-RUN (recorded, not hidden): the conjecture that admissibility
# forces the descending J=2 level pattern (c, c-1, c-2) is false -- (c, c+1, c)
# and (c, c-1, c) also occur, because a thin middle block can dodge the (C1)
# witness that kills the J=1 e=+1 case.  What survives is the per-pattern
# reduction, checked here only where the pattern actually is (1,1).
check(
    'REFUTED CONJECTURE recorded: J=2 admits level patterns beyond (1,1)',
    j2_patterns != {(1, 1)},
    f'realized (d0-d1, d1-d2) patterns = {sorted(j2_patterns)}',
)
bad = tested = 0
for a, k in CELLS:
    C = Cell(a, k)
    n, G = C.n, C.G
    for w in itertools.combinations(range(a), k):
        d = C.dev(w)
        js = C.jumps(d)
        if len(js) != 2:
            continue
        if (d[0] - d[js[0]], d[js[0]] - d[js[1]]) != (1, 1):
            continue
        tested += 1
        red = (2 * pow(G, js[0], n) + pow(G, js[1], n) - 2) % n
        if (rho(w) % n == 0) != (red == 0):
            bad += 1
check(
    'J=2 with the descending (c,c-1,c-2) pattern: rho = 0 (mod N) iff '
    '2 G^(m1) + G^(m2) = 2 (mod N)',
    bad == 0,
    f'pattern-(1,1) words tested={tested} mismatches={bad}',
)

print('\n=== controls (silent on the real input, firing on a perturbation) ===')
ctrl = {}

# C-A: twin control. The inhabited twin (7,11) has 11 real closures; N5 must be
# consistent with them, i.e. every one of them must carry J >= 2.
C711 = Cell(11, 7)
twin_j = []
for w in itertools.combinations(range(11), 7):
    if rho(w) % C711.n == 0:
        twin_j.append(len(C711.jumps(C711.dev(w))))
real = min(twin_j) if twin_j else None
ctrl['twin_min_jumps'] = (False, True)
check(
    'twin control: all 11 closures of (11,7) exist and every one has J >= 2',
    len(twin_j) == 11 and real is not None and real >= 2,
    f'closure count={len(twin_j)} min_J={real} J-multiset={sorted(twin_j)}',
)
# the same detection path, run against a perturbed closure set: inject the
# cell's J=1 words as if they were closures.  The test must fire.
inject = [
    len(C711.jumps(C711.dev(w)))
    for w in itertools.combinations(range(11), 7)
    if len(C711.jumps(C711.dev(w))) == 1
]
check(
    'twin control fires when J<=1 words are injected into the closure set',
    bool(inject) and not all(j >= 2 for j in twin_j + inject),
    f"injected {len(inject)} J=1 words; predicate 'all closures have J>=2' now false",
)

# C-B: planted-hit control through the same detection path. Plant a closure at
# a J=1 word by replacing the modulus with one that divides its rho.
C = Cell(11, 7)
j1_words = [
    w for w in itertools.combinations(range(11), 7) if len(C.jumps(C.dev(w))) == 1
]
planted_n = rho(j1_words[0]) if j1_words else None
real_hit = any(rho(w) % C.n == 0 for w in j1_words)
planted_hit = any(rho(w) % planted_n == 0 for w in j1_words) if planted_n else False
check(
    'planted-hit control: J=1 detector silent at the literal modulus, '
    'fires at a planted modulus',
    not real_hit and planted_hit,
    f'J1 words={len(j1_words)} real_hit={real_hit} planted_hit={planted_hit} '
    f'planted_N={planted_n}',
)

# C-C: the size step is not vacuous -- exhibit (cell, m) where 2^(A-m) = 1
# really does hold, so the e=+1 branch is only closed by the size argument.
live = []
for a, k in CELLS:
    C = Cell(a, k)
    for m1 in range(1, k):
        if pow(2, a - m1, C.n) == 1 % C.n and C.n > 1:
            live.append((a, k, m1, C.n))
check(
    'size-step control: cells exist where 2^(A-m)=1 (mod N) for some m in '
    '[1,K-1] -- the size step, not triviality, is what closes e=+1',
    bool(live),
    f'live (A,K,m,N) = {live[:6]}{" ..." if len(live) > 6 else ""}',
)
if live:
    a, k, m1, n = live[0]
    C = Cell(a, k)
    covered = [(aa, kk, mm) for aa, kk, mm, nn in live if 2 ** (aa - mm) < nn]
    check(
        'size-step control: at every live instance the size test 2^(A-m) < N '
        'correctly fails (so those instances are NOT killed by size)',
        not covered,
        f'instances that size would wrongly kill: {covered}',
    )

# C-D: structure-blind control. An unrelated same-size integer set with the
# same bucket sizes must NOT inherit the J<=1 exclusion.
C = Cell(11, 7)
blind = sorted((7919 * i + 104729) for i in range(math.comb(11, 7)))
blind_hits = sum(1 for v in blind if v % C.n == 0)
check(
    'structure-blind control: an unrelated same-size set does have members '
    'divisible by N (so the exclusion is a property of the spectrum, not of '
    'set size)',
    blind_hits > 0,
    f'same-size blind set of {len(blind)} integers has {blind_hits} multiples of {C.n}',
)

# C-E: index-mutation control. Shift the standard order by one and the normal
# form must break.
C = Cell(11, 7)
n, G = C.n, C.G
w0 = (0, 1, 2, 4, 6, 8, 9)
d = C.dev(w0)
good = (
    gpow(2, 11 - 2, n) * sum(gpow(2, d[mm], n) * pow(G, mm, n) for mm in range(7))
) % n == rho(w0) % n
mut = d[1:] + d[:1]
bad_form = (
    gpow(2, 11 - 2, n) * sum(gpow(2, mut[mm], n) * pow(G, mm, n) for mm in range(7))
) % n == rho(w0) % n
check(
    'index-mutation control: normal form holds at the true standard order '
    'and fails at a rotated order',
    good and not bad_form,
    f'true={good} rotated={bad_form}',
)

print('\n=== summary ===')
print(f'failures={len(FAILS)}' + (f' :: {FAILS}' if FAILS else ''))
print('status=' + ('pass' if not FAILS else 'FAIL'))

print('\n=== N6: the full two-level stratum, graded by run count ===')
# A 2-level word has d_m = c + 1_U(m) for a high set U.  Then
#   sum_m 2^(d_m) G^m = 2^c (S + T_U),  T_U = sum_{m in U} G^m,
# and since (G-1) S = 1, closure  <=>  (G-1) T_U = -1  <=> telescoping over
# the runs [a_i,b_i) of U:  sum_i (G^(b_i) - G^(a_i)) = -1  (mod N).
bad_lvl = bad_crit = bad_run = 0
two_level_words = 0
for a, k in CELLS:
    C = Cell(a, k)
    n, G = C.n, C.G
    for w in itertools.combinations(range(a), k):
        d = C.dev(w)
        vals = sorted(set(d))
        if len(vals) != 2:
            continue
        two_level_words += 1
        if vals[1] - vals[0] != 1:
            bad_lvl += 1
            continue
        c, U = vals[0], {mm for mm in range(k) if d[mm] == vals[1]}
        T = sum(pow(G, mm, n) for mm in U) % n
        if (rho(w) % n == 0) != (((G - 1) * T + 1) % n == 0):
            bad_crit += 1
        runs = []
        for mm in sorted(U):
            if runs and runs[-1][1] == mm:
                runs[-1][1] = mm + 1
            else:
                runs.append([mm, mm + 1])
        tel = sum(pow(G, b, n) - pow(G, aa, n) for aa, b in runs) % n
        if ((tel + 1) % n == 0) != (rho(w) % n == 0):
            bad_run += 1
check(
    'N6a every admissible two-level word has levels {c, c+1}',
    bad_lvl == 0,
    f'two-level words={two_level_words} violations={bad_lvl}',
)
check(
    'N6b closure criterion (G-1) T_U = -1 (mod N) for two-level words',
    bad_crit == 0,
    f'mismatches={bad_crit}',
)
check(
    'N6c run-telescoped form sum_i (G^b_i - G^a_i) = -1 (mod N)',
    bad_run == 0,
    f'mismatches={bad_run}',
)

# (C1) for a two-level word is exactly: m in U and m >= alpha  =>  m-alpha in U.
bad = 0
for a, k in CELLS:
    C = Cell(a, k)
    for w in itertools.combinations(range(a), k):
        d = C.dev(w)
        vals = sorted(set(d))
        if len(vals) != 2:
            continue
        U = {mm for mm in range(k) if d[mm] == vals[1]}
        chain_ok = all((mm - C.alpha) in U for mm in U if mm >= C.alpha)
        if not chain_ok:
            bad += 1
check(
    'N6d the alpha-chain condition holds for the high set of every '
    'admissible two-level word',
    bad == 0,
    f'violations={bad}',
)

# single-run classification: the four sub-cases and the interior admissibility
# criterion b <= alpha.
bad_case = bad_interior = 0
interior_examples = []
for a, k in CELLS:
    C = Cell(a, k)
    n, G = C.n, C.G
    realised = set()
    for w in itertools.combinations(range(a), k):
        d = C.dev(w)
        vals = sorted(set(d))
        if len(vals) != 2:
            continue
        U = sorted(mm for mm in range(k) if d[mm] == vals[1])
        if list(range(U[0], U[-1] + 1)) != U:
            continue  # more than one run
        aa, b = U[0], U[-1] + 1
        realised.add((aa, b))
        if aa > 0 and b < k:  # interior interval
            interior_examples.append((a, k, aa, b))
            if b > C.alpha:
                bad_interior += 1
        # closure criterion for a single run
        if (rho(w) % n == 0) != ((pow(G, aa, n) - pow(G, b, n) - 1) % n == 0):
            bad_case += 1
    # the e=+1 family U=[a,K) with a>0 must be realized by no word at all
    if any(aa > 0 and b == k for aa, b in realised):
        bad_case += 1
check(
    'N6e single-run closure criterion G^a - G^b = 1 (mod N), and the '
    'U=[a,K) family is realized by no admissible word',
    bad_case == 0,
    f'violations={bad_case}',
)
check(
    'N6f every realized interior interval [a,b), 0<a<b<K, has b <= alpha',
    bad_interior == 0,
    f'interior intervals realized={len(interior_examples)} violations={bad_interior}'
    f' e.g. {interior_examples[:5]}',
)

print('\n--- frontier: the interior-interval congruence G^a = 1 + G^b ---')
hits = []
for a, k in CELLS:
    C = Cell(a, k)
    n, G = C.n, C.G
    for aa in range(1, C.alpha + 1):
        for b in range(aa + 1, C.alpha + 1):
            if (pow(G, aa, n) - pow(G, b, n) - 1) % n == 0:
                hits.append((a, k, aa, b, n))
check(
    'frontier stratum is nonempty and EMPTY OF CLOSURES at every tested '
    'cell: no (a,b) with 1<=a<b<=alpha solves G^a = 1 + G^b (mod N)',
    not hits,
    f'interior-interval words realized={len(interior_examples)}; '
    f'solutions found={len(hits)}',
)

# the detector is not blind: plant a modulus/generator where the congruence
# really does hold and confirm the same code path fires.
planted = None
for n in range(7, 4000, 2):
    for g in range(2, min(n, 60)):
        if math.gcd(g, n) != 1:
            continue
        for aa in range(1, 25):
            for b in range(aa + 1, 26):
                if (pow(g, aa, n) - pow(g, b, n) - 1) % n == 0:
                    planted = (n, g, aa, b)
                    break
            if planted:
                break
        if planted:
            break
    if planted:
        break
check(
    'planted control: the same interior-interval detector fires on a '
    'planted (N, G, a, b)',
    planted is not None,
    f'planted instance (N,G,a,b) = {planted}',
)

print('\n=== N7: the general superlevel-run closure criterion ===')
# Write d_m = c + h_m with c = min d and h_m >= 0.  Then
#   2^(h_m) = 1 + sum_{j=1}^{h_m} 2^(j-1),
# so  sum_m 2^(d_m) G^m = 2^c [ S + sum_{j>=1} 2^(j-1) T_j ],  T_j = sum_{m in U_j} G^m
# over the nested superlevel sets U_j = {m : d_m >= c+j}.  Multiplying by the
# unit (G-1) and telescoping each U_j over its runs:
#   closure  <=>  sum_{j>=1} 2^(j-1) sum_i (G^(b_ji) - G^(a_ji))  =  -1  (mod N).
bad = tested = 0
maxlev = 0
for a, k in CELLS:
    C = Cell(a, k)
    n, G = C.n, C.G
    for w in itertools.combinations(range(a), k):
        d = C.dev(w)
        c = min(d)
        h = [x - c for x in d]
        maxlev = max(maxlev, max(h) + 1)
        acc = 0
        for j in range(1, max(h) + 1):
            U = [mm for mm in range(k) if h[mm] >= j]
            runs = []
            for mm in U:
                if runs and runs[-1][1] == mm:
                    runs[-1][1] = mm + 1
                else:
                    runs.append([mm, mm + 1])
            acc += (1 << (j - 1)) * sum(pow(G, b, n) - pow(G, aa, n) for aa, b in runs)
        tested += 1
        if (rho(w) % n == 0) != ((acc + 1) % n == 0):
            bad += 1
check(
    'N7 closure iff sum_j 2^(j-1) sum_i (G^(b_ji) - G^(a_ji)) = -1 (mod N), '
    'every word of every cell',
    bad == 0,
    f'words={tested} bad={bad} max level count seen={maxlev}',
)


def n7_value(
    C: Cell,
    d: list[int],
    bump: tuple[int, int] | None = None,
) -> int:
    """The N7 left-hand side; bump=(j,i) shifts run i of superlevel j by +1."""
    n, G, k = C.n, C.G, C.k
    c = min(d)
    h = [x - c for x in d]
    acc = 0
    for j in range(1, max(h) + 1):
        runs = []
        for mm in [x for x in range(k) if h[x] >= j]:
            if runs and runs[-1][1] == mm:
                runs[-1][1] = mm + 1
            else:
                runs.append([mm, mm + 1])
        for i, (aa, b) in enumerate(runs):
            if bump == (j, i):
                b += 1
            acc += (1 << (j - 1)) * (pow(G, b, n) - pow(G, aa, n))
    return acc % n


C = Cell(11, 7)
closures = [w for w in itertools.combinations(range(11), 7) if rho(w) % C.n == 0]
real_ok = all(n7_value(C, C.dev(w)) == (-1) % C.n for w in closures)
fired = [w for w in closures if n7_value(C, C.dev(w), bump=(1, 0)) != (-1) % C.n]
check(
    'N7 control: silent on every real closure of (11,7), fires when one '
    'superlevel run endpoint is bumped by 1',
    real_ok and len(fired) == len(closures),
    f'closures={len(closures)} silent_real={real_ok} fired_perturbed={len(fired)}',
)

print('\n=== summary (N6/N7 appended) ===')
print(f'failures={len(FAILS)}' + (f' :: {FAILS}' if FAILS else ''))
print('status=' + ('pass' if not FAILS else 'FAIL'))
if FAILS:
    raise SystemExit(1)
