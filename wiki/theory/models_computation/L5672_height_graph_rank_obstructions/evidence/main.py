"""Construct bounded-height integer excursions and check explicit return paths."""

from tools import Checker, evidence_parser

CHECK = Checker(quiet=True)


def require(condition, label):
    if not CHECK.check(label, bool(condition)):
        raise ValueError(label)


def step(n, base=3, offset=1):
    value = base * n + offset
    exponent = (value & -value).bit_length() - 1
    return value >> exponent, exponent


def build(length):
    powers = [3**j for j in range(length + 1)]
    totals = [p.bit_length() - 1 for p in powers]
    word = [totals[j + 1] - totals[j] for j in range(length)]
    require(set(word) <= {1, 2}, 'balanced exponent alphabet')
    numerator = 0
    for j in range(length):
        numerator = 3 * numerator + 2 ** totals[j]
    modulus = 2 ** (totals[-1] + 1)
    residue = (2 ** totals[-1] - numerator) * pow(powers[-1], -1, modulus) % modulus
    residue += modulus * ((2 - residue) * pow(modulus, -1, 9) % 9)
    height = 2
    while height <= max(36 * modulus, 4 * length):
        height *= 3
    n = residue + 9 * modulus * ((height - residue + 9 * modulus - 1) // (9 * modulus))
    require(
        height <= n < height + 9 * modulus and n % 9 == 2, 'literal CRT representative'
    )
    port = (2 * n - 1) // 3
    require(1 < port < height and port % 2 and port % 3, 'admissible exit port')
    require(step(port) == (n, 1), 'exit edge has exact exponent one')
    current = n
    for e in word:
        current, actual = step(current)
        require(actual == e, 'exact prescribed parity exponent')
        require(
            n < current < 3 * height and current % 3,
            'integer orbit remains in one height band',
        )
    require(
        current * 2 ** totals[-1] == powers[-1] * n + numerator,
        'complete affine identity',
    )
    print('horizon', length, 'constructed with', len(str(height)), 'height digits')


def check_path(path, base=3, offset=1):
    for n, successor in zip(path, path[1:]):
        require(step(n, base, offset)[0] == successor, 'literal path edge')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    for length in (1, 2, 4, 16, 64, 256, 1024):
        build(length)
    check_path([43, 65, 49])
    require(43 < 49 < 54 < 65 < 162, 'first return increases')
    path = [143, 215, 323, 485, 91, 137, 103, 155]
    check_path(path)
    require(
        all(n % 2 and n % 3 and n < 486 for n in path),
        'coprime bounded next-port witness',
    )
    require(155 > 143 and step(155)[0] >= 162, 'next exit port increases')
    check_path([5, 7, 5], 3, -1)
    check_path([37, 55, 41, 61, 91, 17, 25, 37], 3, -1)
    check_path([33, 83, 13, 33], 5, 1)
    check_path([17, 43, 27, 17], 5, 1)
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
