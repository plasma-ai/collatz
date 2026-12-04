"""Literal cycle controls for first-visit renewal and compensated basin mass."""
from fractions import Fraction as F
import importlib.util
import json
import math
from pathlib import Path
from checks import require
BASE = Path(__file__).resolve().parents[1] / 'output'
BASE.mkdir(exist_ok=True)
spec = importlib.util.spec_from_file_location('density', Path(__file__).resolve().parents[3] / 'arithmetic_boundary/evidence/util/density.py')
old = importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)
profiles = [('terminal', (4,), 3, 1), ('rational19_5', (8, 2, 2), 3, 1), ('rational5_7', (8, 2), 3, 1), ('plus5_13', (32, 2, 2), 5, 1), ('plus5_17', (8, 2, 8), 5, 1), ('minus3_5', (4, 2), 3, -1), ('minus3_17', (16, 2, 2, 2, 4, 2, 2), 3, -1), ('threshold10', (10, 2, 2, 2, 2, 4, 4, 2, 4), 3, 1)]
rows = []
for name, Q, m, sign in profiles:
    cycle = old.solve_profile(Q, m, sign)
    r = len(cycle)
    require(len(set(cycle)) == r and min(cycle) > 0, 'failed check at source line 28')
    nxt = {cycle[j - 1]: cycle[j] for j in range(r)}
    thresholds = {cycle[j - 1]: Q[j] for j in range(r)}
    leaves = []
    for y in cycle:
        for a in range(8, 80):
            q = 2 ** a
            leaf = (q * y - sign) / m
            if leaf.denominator == y.denominator and leaf > max(cycle) and (leaf not in nxt):
                require(leaf.numerator % 2 and leaf.denominator % 2, 'failed check at source line 37')
                nxt[leaf], thresholds[leaf] = (y, q)
                leaves.append(leaf)
                break
        else:
            raise AssertionError('No literal leaf')
    require(all((thresholds[n] * nxt[n] == m * n + sign for n in nxt)), 'failed check at source line 43')
    lap_slope = F(m ** r, math.prod(Q))
    exponent_checks = []
    for exponent in (1, 2):
        weights = {n: F(m, thresholds[n]) ** exponent for n in nxt}
        first = {n: F(0) for n in nxt}
        for source in nxt:
            v, w, seen = (source, F(1), set())
            while v not in seen:
                seen.add(v)
                first[v] += w
                w *= weights[v]
                v = nxt[v]
        rows_y = []
        for y in nxt:
            incoming = sum((weights[p] * first[p] for p in nxt if nxt[p] == y), F(0))
            if y in cycle:
                entry = 1 + sum((weights[p] * first[p] for p in leaves if nxt[p] == y), F(0))
                defect = lap_slope ** exponent * entry
            else:
                entry, defect = (F(0), F(0))
            require(incoming == first[y] - 1 + defect, 'failed check at source line 64')
            rows_y.append(dict(y=str(y), first=str(first[y]), incoming=str(incoming), entry=str(entry), defect=str(defect)))
        exponent_checks.append(dict(exponent=exponent, rows=rows_y))
    basin = {n: F(0) for n in nxt}
    for source in nxt:
        v, seen = (source, set())
        while v not in seen:
            seen.add(v)
            basin[v] += source ** (-2)
            v = nxt[v]
    require(all((basin[nxt[n]] >= basin[n] for n in nxt)), 'failed check at source line 80')
    require(all((basin[nxt[n]] == basin[n] for n in cycle)), 'failed check at source line 81')
    require(all((basin[nxt[n]] > basin[n] for n in leaves)), 'failed check at source line 82')
    rows.append(dict(name=name, m=m, sign=sign, Q=Q, cycle=list(map(str, cycle)), original_unit_denominator=math.lcm(*(x.denominator for x in cycle)), lap_slope=str(lap_slope), first_visit_identity=exponent_checks, compensated_flat_cycle_edges=r, strict_leaf_edges=len(leaves)))
    print(name, 'lap slope', lap_slope, 'literal leaves', len(leaves), 'renewal exact; compensated cycle edges flat', r, flush=True)
(BASE / 'first_visit_renewal.json').write_text(json.dumps(rows, indent=2))
