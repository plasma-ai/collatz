"""Try to refute a universal early-envelope plateau before using it."""
from shared import need, OUTPUT
from fractions import Fraction as F
from pathlib import Path
import json
from odd_scalar_envelope import calc
from first_return_price import v2

def main():
    out = []
    for z in [2, 4, 6, 8, 10, 14, 18, 38, 162]:
        e = v2(z)
        q = z >> e
        k = e + v2(3 ** e * q - 1)
        small = calc(z, 0, k + 1, 80)
        large = calc(z, 0, 30, 80)
        row = dict(z=z, small_end=k + 1, small=small, large=large, improvement=F(large['envelope']) > F(small['envelope']))
        need(F(large['envelope']) == F(small['envelope']), 'finite extension plateau')
        out.append(row)
        print(z, k + 1, small['envelope'], large['envelope'], row['improvement'], flush=True)
    (OUTPUT / 'early_plateau_test.json').write_text(json.dumps(out, indent=2) + '\n')
    print('PASS', flush=True)
if __name__ == '__main__':
    main()
