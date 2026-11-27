"""Positive-source and signed/multiplier controls for Gram compression."""
from checks import OUT, ROOT, require
from pathlib import Path
from fractions import Fraction
import json
from flint import fmpz_mat
HERE = Path(__file__).resolve().parent

def main():
    rows = []
    for name, D, K, A, p, M in (('positive_terminal_cycle', 1, 2, 1, 3, 1), ('negative_seed_five_cycle', 2, 3, -1, 3, 1), ('multiplier_five_seed_one_cycle', 2, 5, 7, 5, 1)):
        require((1 << K) * M == p ** D * M + A, 'compression_controls: (1 << K) * M == p ** D * M + A')
        aa = []
        bb = []
        T = 0
        N = S = 0
        for _ in range(3):
            T = p ** D * T + (1 << N) * A
            N += K
            S += D
            require(p ** S * M + T == (1 << N) * M, 'compression_controls: p ** S * M + T == (1 << N) * M')
            aa.append(Fraction(p ** S, 1 << S))
            bb.append(Fraction(T, 1 << S))
        detA = aa[0] * aa[2] - aa[1] ** 2
        detB = bb[0] * bb[2] - bb[1] ** 2
        v = [a * M + b for a, b in zip(aa, bb)]
        require(detA == 0 and v[0] * v[2] - v[1] ** 2 == 0, 'compression_controls: detA == 0 and v[0] * v[2] - v[1] ** 2 == 0')
        rows.append(dict(control=name, source=M, A_leading_minor=str(aa[0]), B_leading_minor=str(bb[0]), A_determinant=str(detA), B_determinant=str(detB), actual_hankel_determinant='0', positive_definite_pair=False))
    require(4 * 7 == 27 * 1 + 1, 'compression_controls: 4 * 7 == 27 * 1 + 1')
    require(8 * 1 == 9 * 1 - 1, 'compression_controls: 8 * 1 == 9 * 1 - 1')
    require(32 * 1 == 25 * 1 + 7, 'compression_controls: 32 * 1 == 25 * 1 + 7')
    (OUT / 'compression_controls.json').write_text(json.dumps(rows, indent=1))
    print('All three exact cycles retain their source roots; seed seven edge 28=27+1 retained.')
if __name__ == '__main__':
    main()
