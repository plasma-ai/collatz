"""Read the retained closed numerator words and replay literal-unit rows."""
from fractions import Fraction
from functools import reduce
from math import gcd
from pathlib import Path
from util.support import require
import json
HERE = Path(__file__).resolve().parents[1] / 'assets'
records = json.loads((HERE / 'mixed_return_controls.json').read_text())['closed_rational_controls']
for c in records:
    ns = c['numerator_word']
    es = c['exponents']
    q = c['q']
    require(q > 0 and q % 2 == 1 and (len(ns) == len(es) == c['length']), "exact obligation: q > 0 and q % 2 == 1 and (len(ns) == len(es) == c['length'])")
    require(all((n > q and n % 2 == 1 and (gcd(n, q) == 1) for n in ns)), 'exact obligation: all((n > q and n % 2 == 1 and (gcd(n, q) == 1) for n in ns))')
    require(len(set(ns)) == len(ns), 'exact obligation: len(set(ns)) == len(ns)')
    for i, (n, e) in enumerate(zip(ns, es)):
        require(e % 2 == 1 and 3 * n + q == 2 ** e * ns[(i + 1) % len(ns)], 'exact obligation: e % 2 == 1 and 3 * n + q == 2 ** e * ns[(i + 1) % len(ns)]')
        require((3 * n + q) // 2 ** e % 2 == 1, 'exact obligation: (3 * n + q) // 2 ** e % 2 == 1')
    require(reduce(gcd, (n + q for n in ns)) == c['G'] == 6, "exact obligation: reduce(gcd, (n + q for n in ns)) == c['G'] == 6")
    require(str(Fraction(min(ns), q)) == c['min_x'], "exact obligation: str(Fraction(min(ns), q)) == c['min_x']")
    require(sum(es) == c['E'], "exact obligation: sum(es) == c['E']")
    require(c['G'] <= 2 * q, "exact obligation: c['G'] <= 2 * q")
    print(json.dumps(dict(length=len(ns), E=sum(es), q=q, G=c['G'], min_x=c['min_x'], passed=True)))
require([(c['length'], c['q'], c['G']) for c in records] == [(27, 1170495537221, 6), (82, 420491770248316829, 6)], "exact obligation: [(c['length'], c['q'], c['G']) for c in records] == [(27, 1170495537221, 6), (82, 420491770248316829, 6)]")
