"""Exact algebraic first test for the local-remainder projection.

No existence of a zero lower pencil is asserted.  This checks the resulting
integer-clearing and norm identities on literal bounded lower recipes,
including noncomparable widths and nonunit odd denominators.
"""
from obligations import require
from collections import Counter
from pathlib import Path
import json
import math
from source import g, literal, mpz, strip, uod_word

def run(seed):
    src = literal(uod_word(seed)[0])
    H = min(src['h'])
    n, D, byh = (src['n'], src['D'], src['byh'])
    stats = Counter()
    examples = []
    for B in range(H + 10, H + 41, 3):
        for delta in range(-2, 3):
            for d in range(1, 9):
                for e in range(1, 9):
                    b, c = (byh[B][0], byh[B - d][0])
                    bp, cp = (byh[B + delta][-1], byh[B + delta - e][-1])
                    if len({b, c, bp, cp}) < 4:
                        continue
                    Ud, Ue = ((1 << d) - 1, (1 << e) - 1)
                    sc = 1 << max(0, -delta)
                    M = sc * Ud * Ue
                    gd = sc * Ue
                    ge = (1 << max(0, delta)) * Ud
                    coeffs = {b: gd, c: -gd, bp: -ge, cp: ge}
                    z = sum((a * n[t] for t, a in coeffs.items()), mpz(0))
                    require(sum(coeffs.values()) == 0, 'exact obligation: sum(coeffs.values()) == 0')
                    annular = sum((g.mpq(a) * g.mpq(2) ** (-src['h'][t]) for t, a in coeffs.items()))
                    require(annular == 0, 'exact obligation: annular == 0')
                    stats['literal_remainders'] += 1
                    if not z:
                        stats['zero'] += 1
                        continue
                    nm = strip(mpz(M))
                    nz = strip(z)
                    stats['small_local_norm'] += nz < D * nm
                    for m in (d, 2 * d, 3 * d + 1, 5 * d + 2):
                        q = Ud // ((1 << math.gcd(m, d)) - 1)
                        require(strip(mpz(q) * z) == strip(mpz(q)) * nz, 'exact obligation: strip(mpz(q) * z) == strip(mpz(q)) * nz')
                        require(strip(mpz(q)) >= 1, 'exact obligation: strip(mpz(q)) >= 1')
                        stats['top_factor_identities'] += 1
                    f1 = Ue // ((1 << math.gcd(d, e)) - 1)
                    f2 = Ud // ((1 << math.gcd(d, e)) - 1)
                    nonsaturated = strip(mpz(f1)) > 1 and strip(mpz(f2)) > 1
                    stats['nonunit_entry_templates'] += nonsaturated
                    if nonsaturated and len(examples) < 4:
                        examples.append(dict(B=B, delta=delta, d=d, e=e, labels=[b, c, bp, cp], clearing=M, primitive_pencil_entries=[f1, f2], norm_small=bool(nz < D * nm)))
    out = dict(seed=seed, stats=dict(stats), examples=examples)
    print(json.dumps(out), flush=True)
    return out
if __name__ == '__main__':
    result = {'sources': [run(s) for s in (1, 2472)]}
    (Path(__file__).resolve().parents[1] / 'output' / 'projection.json').write_text(json.dumps(result, indent=2))
