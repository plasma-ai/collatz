#!/usr/bin/env python3
"""Probe the exact maximal constancy classes of the JUMP_X1 read vector.

L301's statement part (ii) calls JUMP_X1 "a pure alpha row: every read
constant" with no parameter restriction, while its proof extracts constancy
only on t == 3 (mod 4); the successor repair must carry the qualifier in the
proposition.  This probe establishes WHY 3 mod 4, that a restriction is
necessary, and what the best available statement is.

Claim under test (the lead's observation):

    The JUMP_X1 increment vector over U_PRIMARY = (x, x+1, x-1, x+3, 3x+1) is,
    for EVERY t,
        D(t) = (-1, 1, 1 + Lm(t-1), 1 + Lp(t-1), 1 + Lm(t)),
        Lm(j) := nu2(3^j - 1) = 1 (j odd) / 2 + nu2(j) (j even),
        Lp(j) := nu2(3^j + 1) = 2 (j odd) / 1 (j even).

    L301's tracked gate writes the fourth coordinate as the LITERAL 2.  That
    literal is 1 + Lp(t-1) evaluated at ODD t only; at even t the true value
    is 3.  So the subsequence restriction is not merely in L301's proof prose
    -- it is baked into the evidence assertion, where the tracked grid
    (t == 3 mod 4) makes it invisible.

    Splitting the closed form by parity gives the MAXIMAL constancy classes:

        t odd  (v = nu2(t-1) >= 1):  D = (-1, 1, 3 + v, 2,     2)
        t even (v = nu2(t)   >= 1):  D = (-1, 1, 2,     3, 3 + v)

    i.e. D is constant exactly on each

        C(eps, v) = { t == eps + 2^v  (mod 2^(v+1)) },  eps in {0,1}, v >= 1,

    of density 2^-(v+1).  These PARTITION Z (given t, eps = t mod 2 and
    v = nu2(t - eps); the densities sum to 1).  Equivalently D(t) is a
    function of (t mod 2, nu2(t(t-1))) and of nothing else.

    L301's grid class t == 3 (mod 4) is exactly C(1, 1), the densest odd
    class.  So the successor's qualifier is NECESSARY -- D genuinely varies
    off any single class -- and the classes are individually maximal, no two
    merging.

Verified by direct forward simulation of the tracked map through L301's own
evidence module, over every t in the range, not only the mod-4 grid the
tracked evidence exercises.  Deterministic; runtime well under 10 s; exit 0 =
green.  Writes a structured summary to output/ beside this file.
"""

from __future__ import annotations

import importlib.util
import json
import sys
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent  # .../leads/<slug>/evidence
ROOT = next(parent for parent in HERE.parents if (parent / 'tools' / 'core').is_dir())
CLAIM = ROOT / 'wiki/theory/wall/wallb/d2_d3/L301_horizon_non_closure'
OUT = HERE / 'output'
OUT.mkdir(exist_ok=True)

sys.path.insert(0, str(ROOT))
spec = importlib.util.spec_from_file_location('l301', CLAIM / 'evidence' / 'main.py')
if spec is None or spec.loader is None:
    raise AssertionError(
        f'failed to load module spec from {CLAIM / "evidence" / "main.py"}'
    )
l301 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(l301)

FAIL: list[str] = []


def check(label: str, cond: bool, detail: str = '') -> None:
    """Record and print one named verification check."""
    print(
        f'[{"PASS" if cond else "FAIL"}] {label}' + (f'  -- {detail}' if detail else '')
    )
    if not cond:
        FAIL.append(label)


def nu2(n: int) -> int:
    """Return the 2-adic valuation of a nonzero integer n."""
    if n == 0:
        raise AssertionError('nu2 expects a nonzero integer')
    return (n & -n).bit_length() - 1


TMIN, TMAX = 8, 100
ts = list(range(TMIN, TMAX + 1))

# --- 1. the closed form for D, re-derived by forward simulation at every t
rows = {}
ok_form = ok_struct = True
for t in ts:
    x0 = l301.fam_jump_x1(t)  # 2 * (2^t - 1)
    k0 = l301.horizon_k(x0)
    word, o, end, D = l301.window_profile(x0, k0)
    rows[t] = D
    ok_struct &= (
        k0 == t
        and word == '0' + '1' * (t - 1)
        and o == t - 1
        and end == 2 * 3 ** (t - 1) - 1
    )
    ok_form &= (
        -1,
        1,
        1 + nu2(3 ** (t - 1) - 1),
        1 + nu2(3 ** (t - 1) + 1),
        1 + nu2(3**t - 1),
    ) == D

check(
    f'JUMP_X1 window structure holds at every t in [{TMIN}, {TMAX}], not '
    'only on the tracked t == 3 mod 4 grid',
    ok_struct,
)
check('D(t) = (-1, 1, 1 + Lm(t-1), 1 + Lp(t-1), 1 + Lm(t)) at EVERY t', ok_form)

# --- 2. LTE closed forms, re-derived independently
check(
    'LTE: nu2(3^j - 1) = 1 (j odd) / 2 + nu2(j) (j even), j <= 200',
    all(nu2(3**j - 1) == (1 if j % 2 else 2 + nu2(j)) for j in range(1, 201)),
)
check(
    'LTE: nu2(3^j + 1) = 2 (j odd) / 1 (j even), j <= 200',
    all(nu2(3**j + 1) == (2 if j % 2 else 1) for j in range(1, 201)),
)

# --- 2b. L301's tracked gate hard-codes the 4th coordinate as the literal 2,
#         which is 1 + Lp(t-1) at ODD t only.  Its grid hides that.
check(
    "the tracked read-vector assertion's literal `2` for D_{x+3} is "
    'odd-t-only: it holds at every odd t and FAILS at every even t in '
    'range',
    all(rows[t][3] == 2 for t in ts if t % 2 == 1)
    and all(rows[t][3] == 3 for t in ts if t % 2 == 0),
    'odd t -> 2, even t -> 3, exactly',
)

# --- 3. the maximal constancy classes C(eps, v)
by_D = defaultdict(list)
for t, D in rows.items():
    by_D[D].append(t)

classes = defaultdict(list)
for t in ts:
    eps = t % 2
    classes[(eps, nu2(t - eps))].append(t)

check(
    'C(eps, v) partition the range (eps = t mod 2, v = nu2(t - eps) >= 1)',
    sorted(t for cls in classes.values() for t in cls) == ts
    and all(v >= 1 for _, v in classes),
)
ok_cls = True
for (eps, v), cls in sorted(classes.items()):
    want = (-1, 1, 3 + v, 2, 2) if eps == 1 else (-1, 1, 2, 3, 3 + v)
    Ds = {rows[t] for t in cls}
    ok_cls &= len(Ds) == 1 and next(iter(Ds)) == want
check(
    'on each C(eps, v) the read vector is CONSTANT, equal to '
    '(-1,1,3+v,2,2) for odd t and (-1,1,2,3,3+v) for even t',
    ok_cls,
)
check(
    "C(1, 1) is exactly t == 3 (mod 4) -- L301's grid class",
    classes[(1, 1)] == [t for t in ts if t % 4 == 3]
    and {rows[t] for t in classes[(1, 1)]} == {(-1, 1, 4, 2, 2)},
    f'D = (-1, 1, 4, 2, 2) on {len(classes[(1, 1)])} depths',
)
check(
    'the class densities 2^-(v+1) sum to 1 over eps in {0,1}, v >= 1 '
    '(so the classes partition Z, not just the sampled range)',
    2 * sum(Fraction(1, 1 << (v + 1)) for v in range(1, 60))
    == 1 - Fraction(1, 1 << 59),
)

# --- 4. necessity + maximality: no two classes carry the same read vector
merged = []
keys = sorted(classes)
for i, a in enumerate(keys):
    for b in keys[i + 1 :]:
        if rows[classes[a][0]] == rows[classes[b][0]]:
            merged.append((a, b))
check(
    'distinct classes carry DISTINCT read vectors -- each C(eps, v) is '
    "MAXIMAL and the successor's subsequence qualifier is necessary",
    not merged,
    str(merged),
)
odd_ts = [t for t in ts if t % 2 == 1]
check(
    'D is NOT constant across all odd t (the unqualified L301 (ii) reading)',
    len({rows[t] for t in odd_ts}) > 1,
    f'{len({rows[t] for t in odd_ts})} distinct read vectors on odd t '
    f'in [{TMIN}, {TMAX}]',
)
check(
    'D is NOT constant across all t',
    len({rows[t] for t in ts}) > 1,
    f'{len({rows[t] for t in ts})} distinct read vectors overall',
)
check(
    'D(t) is a function of (t mod 2, nu2(t(t-1))) and nothing else',
    all(len({rows[t] for t in cls}) == 1 for cls in classes.values())
    and len(by_D) == len(classes),
    f'{len(by_D)} distinct D values, {len(classes)} classes in range',
)

summary = {
    'range': [TMIN, TMAX],
    'closed_form': (
        'D(t) = (-1, 1, 1 + Lm(t-1), 1 + Lp(t-1), 1 + Lm(t)); '
        'Lm(j) = nu2(3^j - 1), Lp(j) = nu2(3^j + 1)'
    ),
    'tracked_gate_literal': (
        "L301's read-vector assertion writes D_{x+3} as "
        'the literal 2 = 1 + Lp(t-1) at odd t only'
    ),
    'maximal_constancy_classes': {
        f'C(eps={eps},v={v})': {
            'congruence': f't == {eps + (1 << v)} (mod {1 << (v + 1)})',
            'density': f'2^-{v + 1}',
            'D': list(rows[c[0]]),
            'depths_in_range': c,
        }
        for (eps, v), c in sorted(classes.items())
    },
    'L301_grid_class': 'C(1, 1) = t == 3 (mod 4), D = (-1, 1, 4, 2, 2)',
    'distinct_D_on_odd_t': len({rows[t] for t in odd_ts}),
    'failures': FAIL,
}
(OUT / 'jumpx1_constancy_classes.json').write_text(
    json.dumps(summary, indent=2, sort_keys=True) + '\n', 'utf-8'
)

print()
print('maximal constancy classes of the JUMP_X1 read vector:')
for (eps, v), c in sorted(classes.items()):
    print(
        f'  C(eps={eps}, v={v}): t == {eps + (1 << v)} '
        f'(mod {1 << (v + 1)})   D = {rows[c[0]]}   density 2^-{v + 1}'
    )
print()
print('JUMPX1 CONSTANCY-CLASS LEG: ' + ('PASS' if not FAIL else f'FAIL {FAIL}'))
sys.exit(1 if FAIL else 0)
