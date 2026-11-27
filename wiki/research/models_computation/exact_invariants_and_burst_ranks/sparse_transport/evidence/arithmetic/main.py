"""Exact mixed-source decoding and restricted arithmetic occupation evidence.

Domain: 1062 mixed-word originals plus four fixed-progression lifts; complete
Q paths, unchanged source and companion clocks, inverse markers and source
moduli; Thue-Morse squares of levels 0..7; center switches of lengths
2,4,8,16,32; increasing runs through 32 blocks; Pade degrees 1..12 and
original series of 1,2,4,8,16 blocks; all binary pair words of lengths 1..6
and selected words of lengths 13,32,64; 24 exact short forms; the parity-lift
matrix, all 3553 primitive denominators in the small norm obstruction;
finite rational binary recurrences of degree 1..3 and denominator norm <=2;
primitive same-base bounded-alphabet cancellation; unpaid positive exits;
and the four native control cycles. Both modes check this same domain.

Decisions use exact integers, Fraction and SymPy integer matrices. Float
diagnostics do not support any theorem. Infinite and uniform claims require
the owning written proofs. Expected runtime: under one minute. Required
witnesses are retained in assets; generated output is not a premise.

Run from the repository root:
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/arithmetic/main.py
"""
from __future__ import annotations

import json
from pathlib import Path
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
import mixed
import repetition
import pade
import balanced


def main():
    evidence_parser(__doc__).parse_args()
    sys.set_int_max_str_digits(0)
    checker = Checker(quiet=True)
    mixed.CHECKER = checker
    held = json.loads((HERE / 'assets/witnesses.json').read_text())
    witness = held['balanced']['primitive_zero_control']['witness']
    numerator = [int(c) for c in witness['P']]
    denominator = [int(c) for c in witness['Q']]
    sp = (4, 7, 9, 13, 15)
    tq = (0, 1, 2, 3, 7, 8, 9, 10, 11, 13, 14, 15)
    certificate = [0] * 32
    for coeffs, powers in ((numerator, sp), (denominator, tq)):
        for j, coefficient in enumerate(coeffs):
            for k in powers:
                certificate[j+k] ^= coefficient % 2
    mixed.require(certificate == [1] + [0] * 31,
                  'displayed coprimality certificate over F2')
    mixed.require(denominator == [1, -1, 0, 0, 0, -1, 0, 0, 0, -1,
                                  0, 1, 1, 0, 1, 0, -1],
                  'displayed primitive denominator matches retained coefficients')
    results = {}
    for name, module in (('mixed', mixed), ('repetition', repetition),
                         ('pade', pade), ('balanced', balanced)):
        mixed.CHECKS = 0
        mixed.SEEN.clear()
        result = module.run()
        for key, expected in held[name].items():
            # Normalize SymPy integers exactly as in the retained JSON inputs.
            actual = json.loads(json.dumps(result[key], default=int))
            mixed.require(actual == expected, f'{name}: retained {key} reconstructed')
        results[name] = result
        print(f'{name}: exact source, algebra and scope checks completed')
    out = HERE / 'output'
    out.mkdir(exist_ok=True)
    (out / 'checks.json').write_text(json.dumps(results, indent=2, default=int) + '\n')
    print('Scope: restricted arithmetic suppliers; full positive exit occupation remains open.')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
