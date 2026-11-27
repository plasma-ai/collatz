"""Literal binary dictionaries, original parity guards and balanced prices."""

from paths import OUTPUT

from itertools import product
from pathlib import Path
import json


def require(value, message):
    if not value:
        raise AssertionError(message)


def affine(word):
    a, c, b = 1, 0, 1
    for bit in map(int, word):
        if bit:
            a, c = 3 * a, 3 * c + b
        b *= 2
    return a, c, b


def v2(n):
    return (n & -n).bit_length() - 1


def main():
    out = []
    for words, shift, C, D in [
        (('110', '101'), 5, 2, 3),
        (('11110111000', '11110110100'), 17, 32, 4),
    ]:
        vals = [affine(w) for w in words]
        a, c0, b = vals[0]
        require(vals[1][0] == a and vals[1][2] == b, 'same count and length')
        delta = vals[1][1] - c0
        require((a - b) * shift == c0, 'literal constant-removing shift')
        witnesses = []
        for code in product((0, 1), repeat=8):
            # A real following macro is kept as a normalization/depth guard.
            guarded = code + (0,)
            word = ''.join(words[e] for e in guarded)
            aa, cc, bb = affine(word)
            source = -cc * pow(aa, -1, bb) % bb
            require(source > 0, 'positive actual finite original')
            states = [source]
            for bit in map(int, word):
                z = states[-1]
                require(z % 2 == bit, 'actual literal parity at every step')
                states.append((3 * z + 1) // 2 if bit else z // 2)
            L = len(words[0])
            ys = []
            for j in range(9):
                y, rem = divmod(states[j * L] + shift, delta)
                require(rem == 0 and y > 0, 'guarded normalized ordinary source')
                ys.append(y)
            require(
                all(b * ys[j + 1] == a * ys[j] + code[j] for j in range(8)),
                'same-source binary recurrence at every guarded macro',
            )
            require(all(v2(z + 1) <= D for z in states[: 8 * L]), 'literal depth bound')
            witnesses.append(dict(code=code, original_x=source, normalized_y=ys[0]))
        require(a * C * C < b * b, 'strict balanced coefficient price')
        out.append(
            dict(
                words=words,
                a=a,
                b=b,
                constants=[v[1] for v in vals],
                shift=shift,
                normalizing_divisor=delta,
                M=1,
                coefficient_base=C,
                depth_bound=D,
                balanced_ratio_numerator=a * C * C,
                balanced_ratio_denominator=b * b,
                witnesses=witnesses,
            )
        )
        print(
            words,
            'a,b,delta',
            a,
            b,
            delta,
            'actual guarded prefixes',
            len(witnesses),
            flush=True,
        )
    (OUTPUT / 'literal_blocks.json').write_text(json.dumps(out, indent=1) + '\n')
    print('ALL ADDITIONAL BLOCK CHECKS PASS', flush=True)


if __name__ == '__main__':
    main()
