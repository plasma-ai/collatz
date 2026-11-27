"""Resolve the one improving signed-glue witness before treating it as a lead."""

from __future__ import annotations

import json
from fractions import Fraction as Q
from pathlib import Path

import flint

HERE = Path(__file__).resolve().parents[1] / 'output'
from .probe import ck, image, profile, shift, w


def main():
    bl = [(j + 2, 1) for j in range(60)]
    bl[20] = (23, 1)
    o1, A1, B1 = w.certificate(bl, 11, 8, 1, verify_identity=False)
    o2, A2, B2 = w.certificate(bl, 12, 6, 1, verify_identity=False)
    toflint = lambda P: flint.fmpz_poly([P.get(i, 0) for i in range(max(P) + 1)])
    fromflint = lambda P: {i: int(a) for i, a in enumerate(P) if a}
    rows = []
    for name, A, B in [
        ('left', A1, B1),
        ('right', A2, B2),
        (
            'constant_glue',
            w.padd({i: 3 * a for i, a in A1.items()}, A2, -2),
            w.padd({i: 3 * a for i, a in B1.items()}, B2, -2),
        ),
        ('q_shift_glue', w.padd(A1, shift(A2, 1), -1), w.padd(B1, shift(B2, 1), -1)),
    ]:
        prof, gain = profile(A, B, bl)
        polygcd = toflint(A).gcd(toflint(B))
        a = image(A, prof['L'])
        b = image(B, prof['L'])
        row = dict(
            name=name,
            profile=prof,
            q_gcd=[int(z) for z in polygcd],
            evaluated_a=a,
            evaluated_b=b,
        )
        if polygcd.degree() > 0:
            AA, rem = divmod(toflint(A), polygcd)
            ck(not rem, 'A quotient exact')
            BB, rem = divmod(toflint(B), polygcd)
            ck(not rem, 'B quotient exact')
            row['quotient'] = profile(fromflint(AA), fromflint(BB), bl)[0]
        rows.append(row)
    ck(3**6 - 2**7 == 601, 'odd factor resonance')
    constant = rows[2]
    shifted = rows[3]
    ga = constant['profile']['content']
    gb = shifted['profile']['content']
    ck(
        constant['evaluated_a'] // ga == shifted['evaluated_a'] // gb
        and constant['evaluated_b'] // ga == shifted['evaluated_b'] // gb,
        'constant and shifted forms have the same primitive evaluated direction',
    )
    constant_gain = Q(2 ** constant['profile']['order'] * ga, constant['profile']['U'])
    quotient = shifted['quotient']
    quotient_gain = Q(2 ** quotient['order'] * quotient['content'], quotient['U'])
    ck(quotient_gain > constant_gain, 'quotient lift improves the exact rational gain')
    (HERE / 'glue_witness.json').write_text(json.dumps(rows, indent=2))
    print(
        json.dumps(
            [
                {
                    'name': row['name'],
                    'gain_bits': row['profile']['gain_bits'],
                    'content': row['profile']['content'],
                    'q_gcd': row['q_gcd'],
                    'quotient_gain_bits': row.get('quotient', {}).get('gain_bits'),
                }
                for row in rows
            ],
            indent=2,
        )
    )
