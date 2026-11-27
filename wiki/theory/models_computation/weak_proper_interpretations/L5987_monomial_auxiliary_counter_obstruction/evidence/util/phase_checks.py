"""Exact failures of three attempted extensions of the lane proof."""
from itertools import product
import json
from pathlib import Path
from lane_checks import apply, require
HERE = Path(__file__).resolve().parent
import sys
ROOT = next((p for p in HERE.parents if (p / 'pyproject.toml').is_file()))
OUTPUT = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent / 'output'
OUTPUT.mkdir(parents=True, exist_ok=True)
DATA = ROOT / 'wiki/theory/models_computation/weak_proper_interpretations/L5985_three_counter_support_reduction/evidence/assets/necessary_formula.json'

def main():
    profiles = json.loads(DATA.read_text())['profiles']
    models = []
    for idx in (0, 6, 337):
        expected_support = {0: [[1, 1, 4], [3, 5, 4]],
                            6: [[1, 2, 4], [3, 5, 4]],
                            337: [[3, 1, 4], [5, 3, 4]]}[idx]
        require(profiles[idx] == expected_support, 'named phase witness support')
        w = [[[0] * 3 for _ in range(3)] for _ in (0, 1)]
        if idx == 0:
            w[0][2][2] = w[1][2][2] = 1
            formula = 'a_t=0, c_t=t; b_t=0 after digit 0, and b_t=t-1 after digit 1'
        elif idx == 6:
            w[0][0][0] = w[0][1][1] = 1
            w[1][0][0] = w[1][0][1] = w[1][1][0] = 1
            formula = 'a_t=b_t=t, c_t=0'
        else:
            w[0][0][0] = w[0][0][1] = w[0][1][0] = 1
            w[1][1][0] = w[1][1][1] = 1
            formula = 'max(a_t,b_t)=t, c_t=0; a_t=t after digit 0 and a_t=0 after digit 1'
        count = 0
        for word in product((0, 1), repeat=12):
            x = [0, 0, 0]
            for t, b in enumerate(word, 1):
                x = apply(profiles[idx], w, x, b, True)
                if idx == 0:
                    expected = [0, 0 if b == 0 else t - 1, t]
                    require(x == expected, ('empty auxiliary identity', word, x, expected))
                elif idx == 6:
                    require(x == [t, t, 0], ('missing order identity', word, x))
                else:
                    require(max(x[:2]) == t and x[2] == 0 and (x[0] == (t if b == 0 else 0)), ('finite phase identity', word, x))
                count += 1
        models.append(dict(index=idx, profile=profiles[idx], weights=w, initial=[0, 0, 0], formula=formula, exact_prefix_checks=count, limitation='Not a weak certificate; the identity refutes only the stated extension of the rate proof.'))
    (OUTPUT / 'phase_checks.json').write_text(json.dumps(models, indent=2) + '\n')
    print(json.dumps(dict(models=3, exact_prefix_checks=sum((m['exact_prefix_checks'] for m in models)), scope='All binary words of length 12, with symbolic identities in the report.')))
if __name__ == '__main__':
    main()
