"""First-test scalar rounding against every retained height-two repair."""
from checking import need
from fractions import Fraction
from math import gcd
from pathlib import Path
import json
import sys
ROOT = Path(__file__).resolve().parents[6]
sys.path.append(str(ROOT / 'wiki/theory/g0_cycles/L2466_layered_exit_redistribution/evidence/util'))
from layered_split import HIGH_WORD, solve_layers
from exit_split import nums, setup

def run():
    result = solve_layers(HIGH_WORD)
    w, ns, delta, groups = setup(HIGH_WORD)
    need(len(set(ns)) == len(w), 'len(set(ns)) == len(w)')
    rows = []
    for match in result['matches']:
        nt, dt = nums(match['word'])
        need(dt == delta, 'dt == delta')
        labels = [0] * len(w)
        for label, (_, inds) in zip(match['group_labels'], groups):
            for i in inds:
                labels[i] = label
        zn = [2 ** s * n for s, n in zip(labels, nt)]
        lo = max((Fraction(z, n) for z, n in zip(zn, ns)))
        hi = min((Fraction(z + delta, n) for z, n in zip(zn, ns)))
        residuals = [(lo * n - z) / delta for z, n in zip(zn, ns)]
        width = max(residuals)
        candidates = {Fraction(0)}
        for i in range(len(w)):
            for j in range(i):
                if ns[i] != ns[j]:
                    candidate = Fraction(zn[i] - zn[j], ns[i] - ns[j])
                    if candidate > 0:
                        candidates.add(candidate)
        best_spread = None
        best_slope = None
        best_low = None
        for slope in sorted(candidates):
            p, q = (slope.numerator, slope.denominator)
            rs = [p * n - q * z for n, z in zip(ns, zn)]
            spread = Fraction(max(rs) - min(rs), q * delta)
            if best_spread is None or spread < best_spread:
                best_spread = spread
                best_slope = slope
                best_low = Fraction(min(rs), q * delta)
        rows.append(dict(labels=match['group_labels'], word=match['word'], lo=str(lo), hi=str(hi), possible=lo < hi, required_width=str(width), loss=match['loss'], affine_width=str(best_spread), affine_slope=str(best_slope), affine_offset=str(-best_low)))
    need(len(rows) == 293, 'len(rows) == 293')
    best = min(rows, key=lambda r: Fraction(r['required_width']))
    affine_best = min(rows, key=lambda r: Fraction(r['affine_width']))
    matched = affine_best
    nt, dt = nums(matched['word'])
    labels = [0] * len(w)
    for label, (_, inds) in zip(matched['labels'], groups):
        for i in inds:
            labels[i] = label
    zn = [2 ** s * n for s, n in zip(labels, nt)]
    alpha = Fraction(matched['affine_slope'])
    width = Fraction(matched['affine_width'])
    beta = Fraction(matched['affine_offset']) + (1 - width) / 2
    g = result['g']
    den = delta // g
    congruence = zn[0] // g * pow(ns[0] // g, -1, den) % den
    certificate = None
    for h in range(1, 81):
        d = 2 ** h
        residue = d * congruence % den
        k = round((alpha * d - residue) / den)
        a = residue + k * den
        b = round(beta * d)
        raw = [a * n + b * delta - d * z for n, z in zip(ns, zn)]
        need(all((v % delta == 0 for v in raw)), 'all((v % delta == 0 for v in raw))')
        rs = [v // delta for v in raw]
        if a > 0 and min(rs) >= 0 and (max(rs) < d):
            for i, e in enumerate(w):
                j = (i + 1) % len(w)
                need(2 ** e * rs[j] == 3 * rs[i] + a + b * (2 ** e - 3) - d * 2 ** labels[i], '2 ** e * rs[j] == 3 * rs[i] + a + b * (2 ** e - 3) - d * 2 ** labels[i]')
                need(e + labels[j] - labels[i] == matched['word'][i], "e + labels[j] - labels[i] == matched['word'][i]")
            need(d * 2 ** labels[0] * nt[0] == a * ns[0] + (b - rs[0]) * delta, 'd * 2 ** labels[0] * nt[0] == a * ns[0] + (b - rs[0]) * delta')
            need(gcd(d, delta) == 1, 'gcd(d, delta) == 1')
            certificate = dict(a=a, b=b, d=d, h=h, residues=rs, labels=labels, target=matched['word'], N_target=nt[0], target_gcd=gcd(nt[0], delta), loss=matched['loss'], min_residue=min(rs), max_residue=max(rs))
            break
    need(certificate is not None, 'certificate is not None')
    native = []
    for q, c, start, word in [(3, 1, 1, (2,)), (3, -1, 5, (1, 2)), (3, -1, 17, (1, 1, 1, 2, 1, 1, 4)), (5, 1, 13, (1, 1, 5)), (5, 1, 17, (1, 3, 3))]:
        xs = []
        x = start
        for e in word:
            xs.append(x)
            x = (q * x + c) // 2 ** e
        need(x == start, 'x == start')
        zs = [(31 * x + 1) // 16 for x in xs]
        ss = [(z & -z).bit_length() - 1 for z in zs]
        yy = [z // 2 ** s for z, s in zip(zs, ss)]
        ff = [e + ss[(i + 1) % len(word)] - ss[i] for i, e in enumerate(word)]
        exact = all((2 ** e * zs[(i + 1) % len(word)] - q * zs[i] == c * 2 ** ss[i] for i, e in enumerate(word)))
        legal = min(ff) >= 1
        old_ones = all((ss[i] == ss[(i + 1) % len(word)] for i, e in enumerate(word) if e == 1))
        valid = exact and legal and old_ones
        if valid:
            need(all((2 ** ff[i] * yy[(i + 1) % len(word)] == q * yy[i] + c for i in range(len(word)))), 'all((2 ** ff[i] * yy[(i + 1) % len(word)] == q * yy[i] + c for i in range(len(word))))')
        need(valid == ((q, c, start) in ((3, 1, 1), (5, 1, 17))), 'valid == ((q, c, start) in ((3, 1, 1), (5, 1, 17)))')
        native.append(dict(q=q, c=c, start=start, word=word, z=zs, labels=ss, target_vertices=yy, target_word=ff, valid=valid))
    need(native[-1]['target_vertices'] == [33, 83, 13], "native[-1]['target_vertices'] == [33, 83, 13]")
    output = dict(source=w, K=len(w), Delta=delta, g=result['g'], checked=len(rows), rounding_fits=sum((r['possible'] for r in rows)), best=best, affine_fits=sum((Fraction(r['affine_width']) < 1 for r in rows)), affine_best=affine_best, certificate=certificate, native=native)
    return output
