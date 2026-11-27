"""Complete finite atlas coverage and direct dictionary/admission checks."""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json
import subprocess
import sys

from shared import MATCHED, OUT
from borrowed_cuts import P, need
from mixing_test_lib import rho, mix

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(MATCHED))
from util.sources import physical


def replay(name):
    command = [sys.executable, *(['-O'] if sys.flags.optimize else []),
               str(HERE / (name + '.py'))]
    result = subprocess.run(command, text=True, capture_output=True, check=False)
    (OUT / (name + '.log')).write_text(result.stdout + result.stderr)
    if result.returncode:
        print(result.stderr, file=sys.stderr)
    need(result.returncode == 0, name + ': all exact obligations')
    return json.loads((OUT / (name + '.json')).read_text())


def main():
    replay('cross_selection')
    for a in range(41):
        l, s, c = P(a)
        h = [1] * (a + 3) + [5]
        need(rho(h) == 3**l - 2**l, 'closed expression for Q_a numerator')
        lam, mu = F(40, 43), F(-3, 43)
        need(lam * F(c, 2**s) + mu == F(3**l * mu + rho(h), 2**s),
             'H P_a = Q_a H constant coefficient')
        need((2**(a+8) * 50 - 2**(a+1)) % 81 == 0,
             'ordinary anchor modulo81')
    need(pow(3, 27, 43) == 2
         and next(e for e in range(1, 43) if pow(3, e, 43) == 1) == 42
         and pow(42, 21, 43) == 42,
         'exact modulo43 coupling arithmetic')
    words = json.loads((HERE.parent / 'assets/small_sources.json').read_text())
    minima = []
    for rows in words.values():
        for w in rows:
            row = physical(w)
            minimum = F(int(min(row['nums'])), int(row['q']))
            need(minimum < 5, 'small algebraic fixture is outside the minimum-five domain')
            minima.append(str(minimum))
    witnesses = []
    for w in words['7'][:3]:
        h = sum(([1] * (a+3) + [5] for a in w), [])
        r = F(14, 15)
        target = mix([], h[:21], h[21:], r)
        need(isinstance(target, list), 'literal denominator15 example')
        D = 2**sum(h) - 3**len(h)
        need(gcd(15, D) > 1 and 15 % r.denominator == 0,
             'source residue admits a denominator the sufficient gcd test rejects')
        need(rho(target) == r*rho(h) + (1-r)*rho(h[21:]+h[:21]),
             'same-source fixed-point identity')
        need(rho(target) % 43 != 0, 'admitted example does not remove43')
        witnesses.append(dict(padding=w, ratio=str(r), target=target))
    atlas = replay('joined_even')
    joined = replay('joined_witnesses')
    need(len(atlas) == 16 and len(joined) == 17,
         'sixteen slopes and seventeen recurrent mixed components')
    need(all(r.get('covered_by') for r in joined), 'every mixed component has its checked coverage')
    folded = replay('fold_graph')
    children = folded['run_zeros_39']['children']
    need(len(children) == 1 and children[0]['scan']['counts']['tested'] == 349504
         and children[0]['scan']['counts'].get('literal_target', 0) == 0,
         'admitted square root has no stationary cubic in the full stated phase scope')
    (OUT / 'extra_checks.json').write_text(json.dumps(dict(
        dictionary_padding_range=[0, 40], small_minima=minima,
        denominator15_witnesses=witnesses, atlas_slopes=len(atlas),
        mixed_components=len(joined), child_fold=children[0]['scan']['counts']), indent=2))


if __name__ == '__main__':
    main()
