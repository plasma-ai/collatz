"""Shifted-ray source lattice and a separate direct-center coverage check."""
from __future__ import annotations
from fractions import Fraction as F
from pathlib import Path
from itertools import product
from collections import defaultdict
import json
import math
from center_grid import canonical, records, hist, grid
from common import require
from paths import OUT, WORD_ASSET
HERE = OUT
ASSET = WORD_ASSET

def shifted_lattice():
    M, mj, mk, Nj, Nk, Sj, Sk = (127, 143, 161, 3, 6, 2, 4)
    rj, bj, rk, bk = (2, 1, 4, 1)
    L, T = (Nk - Nj, Sk - Sj)
    Bj = (mj << Nj) - 3 ** Sj * M
    B = (mk << L) - 3 ** T * mj
    Qj, Qk = ((bj << Nj) - 3 ** Sj * rj, (bk << Nk) - 3 ** Sk * rk)
    Dj, Dk = (rj * mj - bj * M, rk * mk - bk * M)
    Lam = (bk * rj << L) - 3 ** T * bj * rk
    require(Bj == B == 1, 'Bj == B == 1')
    require(Bj * Lam - Qj * rk * B == Qk * Dj - (Qj * Dk << L), 'Bj * Lam - Qj * rk * B == Qk * Dj - (Qj * Dk << L)')
    terms = [Bj * Lam, -Qj * rk * B, -Qk * Dj, Qj * Dk << L]
    require(sum(terms) == 0, 'sum(terms) == 0')
    require(all((sum((terms[i] for i in range(4) if mask & 1 << i)) != 0 for mask in range(1, 15))), 'all((sum((terms[i] for i in range(4) if mask & 1 << i)) != 0 for mask in range(1, 15)))')
    g = math.gcd(abs(Qj << L), abs(Qk))
    require(g == 20, 'g == 20')
    source_only = None
    samples = []
    for z in range(-10, 81):
        M2 = M + F((1 << Nk) * z, g)
        mj2 = mj + F((3 ** Sj << L) * z, g)
        mk2 = mk + F(3 ** Sk * z, g)
        dj2 = Dj - F((Qj << L) * z, g)
        dk2 = Dk - F(Qk * z, g)
        require(dj2.denominator == dk2.denominator == 1, 'dj2.denominator == dk2.denominator == 1')
        require(rj * mj2 - bj * M2 == dj2 and rk * mk2 - bk * M2 == dk2, 'rj * mj2 - bj * M2 == dj2 and rk * mk2 - bk * M2 == dk2')
        require((1 << Nj) * mj2 - 3 ** Sj * M2 == Bj, '(1 << Nj) * mj2 - 3 ** Sj * M2 == Bj')
        require((1 << L) * mk2 - 3 ** T * mj2 == B, '(1 << L) * mk2 - 3 ** T * mj2 == B')
        require(all((x.denominator == 1 for x in [M2, mj2, mk2])) == (z % g == 0), 'all((x.denominator == 1 for x in [M2, mj2, mk2])) == (z % g == 0)')
        if z == 5:
            require(M2 == 143 and mj2 == 161 and (mk2 == F(725, 4)), 'M2 == 143 and mj2 == 161 and (mk2 == F(725, 4))')
            source_only = dict(t=z, M=str(M2), mj=str(mj2), mk=str(mk2), Dj=str(dj2), Dk=str(dk2))
        if z in [0, 20, 40, 80]:
            samples.append(dict(t=z, M=str(M2), mj=str(mj2), mk=str(mk2)))
    M2 = 383
    x = 4 * M2 - 1
    banks = [M2]
    for _ in range(2):
        require((x + 1) % 4 == 0 and (x + 1) % 8 != 0, '(x + 1) % 4 == 0 and (x + 1) % 8 != 0')
        require((x + 1) % 3 != 0, '(x + 1) % 3 != 0')
        for _ in range(2):
            require(x % 2 == 1, 'x % 2 == 1')
            x = (3 * x + 1) // 2
        require(x % 2 == 0, 'x % 2 == 0')
        x //= 2
        require((x + 1) % 4 == 0 and (x + 1) % 8 != 0 and ((x + 1) % 3 != 0), '(x + 1) % 4 == 0 and (x + 1) % 8 != 0 and ((x + 1) % 3 != 0)')
        banks.append((x + 1) // 4)
    require(banks == [383, 431, 485], 'banks == [383, 431, 485]')
    return dict(original_x=507, M=M, mj=mj, mk=mk, Nj=Nj, Nk=Nk, Sj=Sj, Sk=Sk, rj=rj, bj=bj, rk=rk, bk=bk, Qj=Qj, Qk=Qk, Dj=Dj, Dk=Dk, Lambda=Lam, g=g, source_integer_only=source_only, integer_samples=samples, actual_shift=dict(x=1531, banks=banks))

def independent_cover_check():
    stored = {r['name']: r for r in json.loads((HERE / 'complete_grid.json').read_text())}
    cs = sorted({F(p, q) for p in range(-6, 7) for q in range(1, 7)})
    counts = []
    for name, original, es in records():
        if name not in stored:
            continue
        row = stored[name]
        ms, ns, ss = hist(es)
        witnesses = {(w['q0'], w['qj']) for w in row['witnesses']}
        require(len(witnesses) == len(row['witnesses']), "len(witnesses) == len(row['witnesses'])")
        checked = hits = 0
        for q0, qj in product(cs, repeat=2):
            a = canonical(ms[0], ms[-1], ns[-1], ss[-1], q0, qj)
            if a is None or a['zero']:
                continue
            checked += 1
            if a['W'] < row['threshold']:
                require((str(q0), str(qj)) in witnesses, '(str(q0), str(qj)) in witnesses')
                require(row['best']['W'] <= a['W'], "row['best']['W'] <= a['W']")
                hits += 1
        counts.append(dict(name=name, direct_pairs=checked, covered_hits=hits))
    seven = canonical(1, 7, 2, 3, F(0), F(0))
    require(seven['W'] == 2, "seven['W'] == 2")
    return dict(direct_counts=counts, seed_seven_global_minimum=seven)

def actual_grid_countercontrols():
    data = json.loads((HERE / 'complete_grid.json').read_text())
    examples = []
    for row in data:
        groups = defaultdict(list)
        for w in row['witnesses']:
            groups[w['r0'], w['b0']].append(w)
        for ray, ws in groups.items():
            best = min(ws, key=lambda w: w['W'])
            for coordinate in ['t', 'k']:
                restricted = [w for w in ws if w[coordinate] == 1]
                one = min(restricted, key=lambda w: w['W']) if restricted else None
                if best[coordinate] > 1 and (one is None or one['W'] > best['W']):
                    examples.append(dict(name=row['name'], M=row['M'], m=row['m'], N=row['N'], S=row['S'], ray=ray, coordinate=coordinate, best=best, best_restricted=one, threshold=row['threshold']))
    tau = next((x for x in examples if x['name'] == 'chronology_379' and x['ray'] == (9092, 81) and (x['coordinate'] == 't')))
    require(tau['best']['W'] == 47849472 and tau['best_restricted']['W'] == 72771072, "tau['best']['W'] == 47849472 and tau['best_restricted']['W'] == 72771072")
    content = next((x for x in examples if x['name'] == 'content_27' and x['ray'] == (2273, 2187) and (x['coordinate'] == 'k')))
    require(content['best']['W'] == 3784968 and content['best_restricted']['W'] == 5939648, "content['best']['W'] == 3784968 and content['best_restricted']['W'] == 5939648")
    return dict(total=len(examples), extra_denominator=tau, source_content=content)

def main():
    ans = dict(lattice=shifted_lattice(), coverage=independent_cover_check(), actual_countercontrols=actual_grid_countercontrols())
    (HERE / 'source_lattice.json').write_text(json.dumps(ans, indent=2) + '\n')
    print('shifted source integer 143 has endpoint bank 725/4; full-integral slice t=0 mod20')
    print(ans['coverage']['direct_counts'])
