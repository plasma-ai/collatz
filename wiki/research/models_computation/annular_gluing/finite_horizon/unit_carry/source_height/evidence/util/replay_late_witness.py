"""Direct exact replay of the retained late-period witness, without its search."""

import json
from bisect import bisect_right
from fractions import Fraction
from pathlib import Path
from util.source_cells import Word, analyse, step, H, ROOT
from unit_carry_evidence.periods import anchored_sieve


def require(condition, message):
    if not condition:
        raise AssertionError(message)


here = (
    ROOT
    / 'wiki/theory/models_computation/annular_gluing/L5722_closed_window_period_coverage/evidence/assets'
)
data = json.loads((here / 'late_period_witness.json').read_text())
m, B, word = (data['integer_source'], data['B'], data['word'])
require(
    type(m) is int and m == 10383226991 and (type(B) is int) and (B == 3400),
    'declared source and precision',
)
require(
    isinstance(word, list)
    and len(word) == 778
    and all((type(a) is int and a > 0 for a in word))
    and (sum(word) == 1032),
    'full positive valuation word',
)
W = Word(word)
r, M = W.residue()
d = (M << B) + 1
delta = (r - m) % M
require(0 < delta < M, 'nonzero exact rational displacement')
p = m * d + delta
q = Fraction(p, d)
require(m < q < m + 2, 'adjacent odd integer localization')
require(q - m < Fraction(1, 1 << B), 'distance to unchanged source')
ps = [p]
for a in word:
    z = 3 * ps[-1] + d
    got = (z & -z).bit_length() - 1
    require(got == a, 'literal rational valuation')
    ps.append(z >> a)
require(min(ps) >= 33 * d, 'all states outside the finite core')
d16 = d**16


def K(t):
    b = ps[t] ** 16
    h = b.bit_length() - d16.bit_length()
    if b < d16 << h:
        h -= 1
    return W.A[t] + h


K0, K1 = (K(0), K(1))
T = bisect_right(W.A, K1) - 1
Ks = [K(t) for t in range(T + 1)]
js = [bisect_right(W.A, k) - 1 for k in Ks]
require(max(js) < W.L, 'every supporting horizon closed')
mus = [max(W.w[t : j + 1]) for t, j in enumerate(js)]
ranks = [ps[t] ** 10 << mus[t] - W.w[t] for t in range(T + 1)]
require(all((R > ranks[0] for R in ranks[1:])), 'all comparisons strictly fail')
require((3**T * p + W.C[T] * d) ** 10 < 2 * (3**T * p) ** 10, 'E_T < 1/10')
require(mus[1] > mus[0], 'positive first-step record defect')
integer = analyse(m, detail=True)
actual_word = [
    integer['As'][j + 1] - integer['As'][j] for j in range(len(integer['As']) - 1)
]
first_wrong = next(
    (j for j, (a, b) in enumerate(zip(word, actual_word), start=1) if a != b)
)
J0 = integer['J0']
require(first_wrong > J0 + 1, 'same original horizon, including its first exit')
require(js[0] == J0, 'same original window endpoint')
require(mus[0] == integer['mus'][0], 'same original record maximum')
require(
    (K0, K1, J0, T, mus[0], mus[1] - mus[0]) == (532, 542, 331, 340, 975, 65),
    'stated full-window quantities',
)
require(integer['first_rank_drop'] == 1, 'actual unchanged integer drops immediately')
before = Word(word[: first_wrong - 1])
after = Word(word[:first_wrong])
rb, Mb = before.residue()
ra, Ma = after.residue()
require(rb == m, 'actual prefix already has the source as its least residue')
require(ra == m + (1 << 534), 'first false unit carry digit, stated exactly')
require(
    first_wrong == 333 and before.A[-1] == 533 and (after.A[-1] == 534),
    'first mismatch addresses',
)
require(
    actual_word[first_wrong - 1] == 4 and word[first_wrong - 1] == 1,
    'first mismatch valuations',
)
neighbors = []
for source in [m, m + 2]:
    formal = W.failure(source)
    require(formal is not None and formal[0], 'all real ranks at adjacent integer')
    cell = anchored_sieve(word, m.bit_length() - 1, point=source)
    require(cell['exclusion_count'] == 0, 'no annular primitive-period exclusion')
    require(
        cell['point_height_below_threshold_count'] == 0, 'no point-height exclusion'
    )
    actual = analyse(source)
    require(
        actual['first_rank_drop'] == 1,
        'both neighboring integer orbits drop immediately',
    )
    require(
        cell['tested_forms'] == 303031
        and cell['point_best']['surplus_bits_floor'] >= 2,
        'complete period family and point-height margin',
    )
    neighbors.append(
        dict(
            m=source,
            formal_T=formal[1],
            actual_first_drop=actual['first_rank_drop'],
            periods=cell,
        )
    )
periods = anchored_sieve(word, m.bit_length() - 1, point=q)
require(
    periods['exclusion_count'] == periods['point_height_below_threshold_count'] == 0,
    'every primitive period at the coherent rational',
)
require(
    periods['tested_forms'] == 303031
    and periods['point_best']['surplus_bits_floor'] >= 2,
    'complete rational period family and margin',
)
cells = W.cells(m, m + 2)
require(
    len(cells) == 1 and cells[0]['complete'] and (cells[0]['failure'] == [m, m + 2]),
    'one complete failing real source interval',
)
require(r >= 1 << m.bit_length(), 'full exact residue misses original annulus')
controls = []
for mult, add, source in [(3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 27)]:
    native = analyse(source, mult=mult, add=add, detail=True)
    native_word = [
        native['As'][i + 1] - native['As'][i] for i in range(len(native['As']) - 1)
    ]
    native_periods = anchored_sieve(
        native_word, source.bit_length() - 1, mult, add, point=source
    )
    require(
        native['first_rank_drop'] is None, 'minimum-rank native cycle remains failing'
    )
    require(
        native_periods['exclusion_count'] == 0, 'native actual cylinder never excluded'
    )
    controls.append(
        dict(
            mult=mult,
            add=add,
            source=source,
            tested_forms=native_periods['tested_forms'],
            exclusion_count=0,
            rank_drop=False,
        )
    )
out = dict(
    source=m,
    k=m.bit_length() - 1,
    B=B,
    L=W.L,
    A=W.A[-1],
    T=T,
    K0=K0,
    K1=K1,
    original_J0=J0,
    common_letters=first_wrong - 1,
    common_A=before.A[-1],
    original_mu0=mus[0],
    original_lambda=mus[0],
    rational_mu_gain=mus[1] - mus[0],
    actual_mu_gain=integer['mus'][1] - integer['mus'][0],
    actual_T=integer['T'],
    first_wrong_letter=first_wrong,
    first_wrong_residue='m+2^534',
    full_residue_bits=r.bit_length(),
    denominator_bits=d.bit_length(),
    source_interval=cells,
    periods=periods,
    neighbors=neighbors,
    native_controls=controls,
)
pass
pass
pass
