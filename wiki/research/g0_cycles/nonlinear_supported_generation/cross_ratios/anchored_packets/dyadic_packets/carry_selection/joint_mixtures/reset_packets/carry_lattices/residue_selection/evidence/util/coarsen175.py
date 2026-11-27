"""Finite coarsening experiment; no universal supplier is claimed."""
from pathlib import Path
from math import gcd
import json
from arithmetic import (BLOCKS, Q, carry, det, decode, integer_prefix, guarded, ordinary_floor, required_floor, require)

HERE = Path(__file__).resolve().parents[1] / "output"
fast_decode = decode

def main(max_power=12, source_floor=False, ordinary=False):
    r = 52
    U, V, W = BLOCKS
    blocks = ((W + U) * 3, (U + V * 3) * 3, V * 15)
    pars = [(len(w), sum(w), carry(w), det(w), integer_prefix(w)) for w in blocks]
    floors = [ordinary_floor(w) if ordinary else required_floor(w) if source_floor else Q(17) for w in blocks]
    minimum = min(floors)
    fn, fd = (minimum.numerator, minimum.denominator)
    require(all((c % 175 == d % 175 == 0 for n, A, c, d, src in pars)), 'coarsening obligation')
    require(r % 5 == 2 and r % 7 == 3, 'coarsening obligation')
    panels = []
    found = []
    literal_examples = []
    n, A, cu, du, srcu = pars[0]
    for s in range(max_power + 1):
        for j in range(2):
            q0 = 2 ** s * 3 ** j
            q = 175 * q0
            root = -cu * pow(du, -1, q0) % q0 if q0 > 1 else 0
            beta = (-r + 175 * ((root + r) * pow(175, -1, q0) % q0)) % q if q0 > 1 else -r % q
            panel = dict(dyadic=s, ternary=j, q=q, candidates=0, first_literal=0, both_literal=0, guarded=0)
            for a in range(1, q):
                if gcd(a, 35) > 1:
                    continue
                first = -2 * q + (a * beta + 2 * q) % q
                for b in range(first, 4 * q + 1, q):
                    if fn * a + fd * b <= fd * q or gcd(gcd(a, b), q) > 1:
                        continue
                    panel['candidates'] += 1
                    cc = a * cu + b * du
                    require(cc % q == 0, 'coarsening obligation')
                    v = fast_decode(cc // q, n, A)
                    if v is None:
                        continue
                    panel['first_literal'] += 1
                    for ci, (m, B, cv, dv, srcv) in enumerate(pars[1:], 1):
                        dd = a * cv + b * dv
                        if dd % q:
                            continue
                        z = fast_decode(dd // q, m, B)
                        if z is None:
                            continue
                        panel['both_literal'] += 1
                        gu = guarded(srcu, v, a, b, q, floors[0])
                        gv = guarded(srcv, z, a, b, q, floors[ci])
                        rec = dict(H=[str(Q(a, q)), str(Q(b, q))], contracting_index=ci, targets=[v, z], guards=[gu, gv])
                        if len(literal_examples) < 10:
                            literal_examples.append(rec)
                        if gu is not None and gv is not None:
                            panel['guarded'] += 1
                            found.append(rec)
            panels.append(panel)
            print(panel, flush=True)
    out = dict(source=blocks, residue175=r, max_power=max_power, panels=panels, source_floor=source_floor, ordinary_floor=ordinary, floors=list(map(str, floors)), maps=found, literal_examples=literal_examples)
    suffix = '_ordinary_floor' if ordinary else '_source_floor' if source_floor else ''
    (HERE / f'joint_175_cover{suffix}.json').write_text(json.dumps(out, indent=2) + '\n')
    print('RESULT', r, 'maps', len(found), flush=True)
