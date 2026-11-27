"""Finite coarsening experiment; no universal supplier is claimed."""
from pathlib import Path
from math import gcd
import json
from arithmetic import (BLOCKS, Q, carry, det, decode, integer_prefix, guarded, ordinary_floor, required_floor, require)

HERE = Path(__file__).resolve().parents[1] / "output"
fast_decode = decode

def run(max_power=8, source_floor=False, ordinary=False):
    U, V, W = BLOCKS
    contract = (V * 5,) + tuple((V * i + U + V * (3 - i) for i in range(4)))
    blocks = (W + U,) + tuple(contract)
    pars = [(len(u), sum(u), carry(u), det(u), integer_prefix(u)) for u in blocks]
    floors = [ordinary_floor(u) if ordinary else required_floor(u) if source_floor else Q(17) for u in blocks]
    minimum = min(floors)
    fn, fd = (minimum.numerator, minimum.denominator)
    require(all((c % 25 == d % 25 == 0 for n, A, c, d, src in pars)), 'coarsening obligation')
    out = []
    panels = []
    seen = set()
    literal_examples = []
    for s in range(max_power + 1):
        for j in range(2):
            q0 = 2 ** s * 3 ** j
            q = 25 * q0
            n, A, cu, du, srcu = pars[0]
            ru = -cu * pow(du, -1, q0) % q0 if q0 > 1 else 0
            panel = dict(dyadic=s, ternary=j, q=q, candidates=0, first_literal=0, both_literal=0, guarded=0)
            for a in range(1, q):
                if a % 5 == 0:
                    continue
                rb = a * ru % q0
                first = -2 * q + (rb + 2 * q) % q0
                for b in range(first, 4 * q + 1, q0):
                    if (2 * a + b) % 5 or fn * a + fd * b <= fd * q or gcd(gcd(a, b), q) > 1:
                        continue
                    panel['candidates'] += 1
                    c1 = (a * cu + b * du) // q
                    require((a * cu + b * du) % q == 0, 'coarsening obligation')
                    v1 = decode(c1, n, A)
                    if v1 is None:
                        continue
                    panel['first_literal'] += 1
                    for ci, (m, B, cv, dv, srcv) in enumerate(pars[1:], 1):
                        if (a * cv + b * dv) % q:
                            continue
                        c2 = (a * cv + b * dv) // q
                        v2 = decode(c2, m, B)
                        if v2 is None:
                            continue
                        panel['both_literal'] += 1
                        g1 = guarded(srcu, v1, a, b, q, floors[0])
                        g2 = guarded(srcv, v2, a, b, q, floors[ci])
                        if len(literal_examples) < 20:
                            literal_examples.append(dict(H=[str(Q(a, q)), str(Q(b, q))], q=q, residue25=-b * pow(a, -1, 25) % 25, contracting_index=ci, targets=[v1, v2], guards=[g1, g2]))
                        if g1 is None or g2 is None:
                            continue
                        panel['guarded'] += 1
                        key = (a, b, q, ci)
                        if key in seen:
                            continue
                        seen.add(key)
                        out.append(dict(H=[str(Q(a, q)), str(Q(b, q))], q=q, residue25=-b * pow(a, -1, 25) % 25, contracting_index=ci, targets=[v1, v2], guards=[g1, g2]))
            panels.append(panel)
            print(panel, flush=True)
    result = dict(source=blocks, max_power=max_power, panels=panels, maps=out, literal_examples=literal_examples, source_floor=source_floor, ordinary_floor=ordinary, floors=list(map(str, floors)), residues=sorted({r['residue25'] for r in out}))
    suffix = '_ordinary_floor' if ordinary else '_source_floor' if source_floor else ''
    (HERE / f'higher_adic_cover{suffix}.json').write_text(json.dumps(result, indent=2) + '\n')
    print('COVER', result['residues'], 'MAPS', len(out), flush=True)
