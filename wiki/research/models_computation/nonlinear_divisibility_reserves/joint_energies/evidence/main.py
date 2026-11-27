"""Exact checks for composite dominance, joint hinges and profile transport.

Run from the repository root:
  uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/joint_energies/evidence/main.py
Default and --quick both run every component. Use --part for a stated subset.
Expected runtime: several minutes, with less than 2 GiB memory. Python integer
and Fraction arithmetic replays literal native paths, every retained dominance
certificate, exact hinge breakpoints, mixed coefficients, controls and the
finite terminal-state closure. No optimizer, network, or scratch input is used.
The accompanying proofs supply the finite-to-universal implications. No check
claims global rank payment or independent mathematical examination.
"""

from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

from util import (
    adjacent,
    block_prefixes,
    block_words,
    certificates,
    creation,
    dominance,
    global_pieces,
    mixed,
    paired,
    profile_switch,
    returns,
    separable,
    switch_contrasts,
    switch_words,
    transport,
)
from util.boundary import data, reserve

from tools import Checker, evidence_parser

ASSETS = Path(__file__).resolve().parent / 'assets'


def dominance_check() -> dict[str, object]:
    """Replay the four retained compatible dominance witnesses."""
    return {
        name: dominance.check(json.loads((ASSETS / f'w_{name}.json').read_text()))
        for name in ('minimal', 'strong', 'lookahead', 'deep')
    }


def diagnostics_check() -> dict[str, object]:
    """Check literal run identities and tapered-window failures."""
    cd = dominance
    cd.require(
        reserve(50) == 10 and reserve(38) == 14,
        'current-run candidate fails on 50 to 38',
    )
    checked = 0
    for n in range(6, 30000, 4):
        if n % 3 == 0:
            continue
        d = data(n)
        m = d['target']
        if m == 2:
            continue
        e = data(m)
        if (d['k'], d['s']) == (e['k'], e['s']):
            cd.require(
                e['d'] == d['d'] - d['k'] - d['s'], 'stable run valuation decrease'
            )
            checked += 1
    taper = []
    for H in (8, 9, 16, 17, 32, 64):
        n = 2**H - 1
        m = cd.model.step(n)
        L, Lp = (2 * H, 2 * H + 2)
        cd.require(
            m == 3 * 2 ** (H - 1) - 1 and m.bit_length() == H + 1, 'literal height jump'
        )
        par = []
        x = m
        for _ in range(Lp):
            par.append(x % 2 if x > 1 else 0)
            if x > 1:
                x = cd.model.step(x)
        cd.require(all(par[j] == 1 for j in range(H - 1)), 'quotient initial odd run')
        old = sum((Fraction(L - j, L) * par[j] for j in range(L)), Fraction())
        new = sum((Fraction(Lp - j, Lp) * par[j] for j in range(Lp)), Fraction())
        lower = Fraction((H - 2) * (H - 1), 4 * H * (H + 1))
        cd.require(new - old >= lower > 0, 'nonvanishing adaptive-window correction')
        taper.append({'H': H, 'correction': str(new - old), 'lower': str(lower)})
    return {'stable_run_checks': checked, 'adaptive_taper': taper}


def main() -> int:
    """Run selected evidence components and propagate every failure."""
    parts = {
        'dominance': dominance_check,
        'hinges': certificates.check,
        'transport': transport.check,
        'paired': paired.check,
        'mixed': mixed.check,
        'diagnostics': diagnostics_check,
        'returns': returns.check,
        'separable': separable.check,
        'adjacent': adjacent.check,
        'global_pieces': global_pieces.check,
        'creation': creation.check,
        'block_prefixes': block_prefixes.check,
        'block_words': block_words.check,
        'switch_words': switch_words.check,
        'profile_switch': profile_switch.check,
        'switch_contrasts': switch_contrasts.check,
    }
    parser = evidence_parser(__doc__)
    parser.add_argument('--part', choices=list(parts))
    args = parser.parse_args()
    checker = Checker()
    for name, function in parts.items():
        if args.part is not None and args.part != name:
            continue
        try:
            result = function()
            print(
                json.dumps({'part': name, 'result': result}, sort_keys=True), flush=True
            )
            checker.check(name, True)
        except (ArithmeticError, ValueError, KeyError, IndexError) as error:
            checker.check(name, False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
